#Requires -Version 7.0
[CmdletBinding()]
param([switch]$PrepareLocks)

$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot

function Invoke-Checked {
    param([string]$Tool, [string[]]$Arguments)
    & $Tool @Arguments
    if ($LASTEXITCODE -ne 0) {
        throw "$Tool $($Arguments -join ' ') failed with exit code $LASTEXITCODE."
    }
}

foreach ($tool in 'python', 'uv', 'node', 'npm') {
    if (-not (Get-Command $tool -ErrorAction SilentlyContinue)) {
        throw "Required tool unavailable: $tool"
    }
}

if (-not $env:DATABASE_URL) {
    throw 'Set DATABASE_URL to an empty, disposable PostgreSQL database named amizh_ci.'
}

$oldDatabaseFlag = $env:AMIZH_TEST_POSTGRES
try {
    Push-Location (Join-Path $root 'backend')
    try {
        if ($PrepareLocks -and -not (Test-Path 'uv.lock')) {
            Invoke-Checked uv @('lock')
        }
        if (-not (Test-Path 'uv.lock')) {
            throw 'Missing backend/uv.lock. Run with -PrepareLocks to generate it.'
        }
        Invoke-Checked uv @('sync', '--locked', '--no-install-project')
        $preflight = @'
import os
from sqlalchemy import create_engine, inspect
from sqlalchemy.engine import make_url

url = make_url(os.environ["DATABASE_URL"])
if url.get_backend_name() != "postgresql" or url.database != "amizh_ci":
    raise SystemExit("Verification requires a disposable PostgreSQL database named amizh_ci.")
engine = create_engine(url)
if inspect(engine).get_table_names():
    raise SystemExit("Verification requires an empty database. No migrations were run.")
'@
        Invoke-Checked uv @('run', '--no-sync', 'python', '-c', $preflight)
        $env:AMIZH_TEST_POSTGRES = '1'
        Invoke-Checked uv @('run', '--no-sync', 'ruff', 'check', 'app', 'tests', 'alembic')
        Invoke-Checked uv @('run', '--no-sync', 'mypy', 'app')
        Invoke-Checked uv @('run', '--no-sync', 'python', '-m', 'compileall', '-q', 'app', 'tests', 'alembic')
        Invoke-Checked uv @('run', '--no-sync', 'alembic', 'upgrade', 'head')
        Invoke-Checked uv @('run', '--no-sync', 'alembic', 'check')
        Invoke-Checked uv @('run', '--no-sync', 'alembic', 'downgrade', 'base')
        Invoke-Checked uv @('run', '--no-sync', 'alembic', 'upgrade', 'head')
        Invoke-Checked uv @('run', '--no-sync', 'pytest')
    } finally {
        Pop-Location
    }

    Push-Location (Join-Path $root 'frontend')
    try {
        if ($PrepareLocks -and -not (Test-Path 'package-lock.json')) {
            Invoke-Checked npm @('install', '--package-lock-only')
        }
        if (-not (Test-Path 'package-lock.json')) {
            throw 'Missing frontend/package-lock.json. Run with -PrepareLocks to generate it.'
        }
        Invoke-Checked npm @('ci')
        Invoke-Checked npm @('test')
        Invoke-Checked npm @('run', 'lint')
        Invoke-Checked npm @('run', 'typecheck')
        Invoke-Checked npm @('run', 'build')
        $playwright = Join-Path (Get-Location) 'node_modules/@playwright/test/cli.js'
        Invoke-Checked node @($playwright, 'install', 'chromium')
        Invoke-Checked npm @('run', 'test:e2e')
    } finally {
        Pop-Location
    }
    Write-Host 'Automated checks passed. Live Supabase and manual visual/Tamil acceptance still require separate evidence.'
} finally {
    $env:AMIZH_TEST_POSTGRES = $oldDatabaseFlag
}
