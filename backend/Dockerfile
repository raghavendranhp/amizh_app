FROM python:3.12-slim
WORKDIR /srv/app
RUN pip install --no-cache-dir uv==0.10.10
COPY pyproject.toml ./
RUN uv sync --no-dev --no-install-project
COPY app ./app
COPY alembic ./alembic
COPY alembic.ini ./
RUN useradd --create-home app
USER app
EXPOSE 8000
CMD ["/srv/app/.venv/bin/uvicorn", "app.main:create_app", "--factory", "--host", "0.0.0.0", "--port", "8000"]
