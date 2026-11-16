# AI integration

Keep Gemini behind LLMService. Interfaces cover document extraction, question/option/explanation/similar-question generation, topic classification and difficulty estimation. Provider adapters transform vendor responses into typed internal records. Services validate schemas, candidate constraints, authorized syllabus IDs and supported languages.

Set timeouts, input/output budgets, bounded retries for transient errors and rate/concurrency limits. Record request ID, operation, model, status, latency and usage counts without capturing secrets, raw submissions or sensitive student data in normal logs. Separate an invalid structured output from a provider outage; expose safe messages and retain approval history.

Send only data needed for the requested task. Inputs and generated content are untrusted. Generated text is draft-only and awaits a teacher review. Keep student weakness assessment deterministic. Sprint 11 establishes the adapter for structured imports, Sprint 12 benchmarks vision and OCR routing, and Sprint 14 exposes teacher authoring tools.
