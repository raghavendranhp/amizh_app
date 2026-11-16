# Question import pipeline

Authorize the teacher and course-independent content scope. Stream to a private generated key, enforce preflight and decompressed limits, store metadata, and create an import batch and durable job. A worker claims a bounded lease, updates progress and retries recoverable errors without duplicating candidates. Use a request ID across the job and vendor calls.

| Source | Processing route |
| --- | --- |
| DOCX | Extract paragraphs and tables natively; reject encrypted or unsupported input; skip OCR |
| Digital PDF | Inspect each page for usable embedded text; extract natively when adequate |
| Scanned PDF and JPG/PNG | Rasterize or normalize within pixel limits; use a Tamil OCR or vision path |
| Handwritten Tamil | Use multimodal extraction and flag uncertainty for human review |

Check text quality by page so mixed PDFs avoid unnecessary OCR. Store source page/span and detected warnings. Normalize structured output into review candidates containing wording, four options, detected answer, explanation, syllabus suggestion and optional confidence. Missing or contradictory fields remain visible and block approval until corrected. Validate file signatures and parser limits, isolate processing and treat document contents as data. [OWASP file upload guidance](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)

Reviewers can edit, approve or reject candidates individually or in batches. Bulk approval applies to valid candidates only and reports remaining issues. Approval is idempotent and creates a curated bank revision once. Publishing remains a separate authorized action. Benchmark Group IV fixtures covering tables, digital text, skewed scans, mixed PDFs and handwritten Tamil. Include bilingual content and uncertain answer keys. Evaluate extraction fidelity, answer accuracy, latency, manual corrections and spend.
