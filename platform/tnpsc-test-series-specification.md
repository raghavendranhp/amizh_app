You are a senior full-stack software architect and engineer. I want you to design and build a production-ready TNPSC-focused online test-series platform. I will build and maintain this project myself, so keep the architecture simple, modular, secure, scalable, and easy to deploy.

## 1. Product Goal

The primary product is a TNPSC Test Series Platform.

The platform should initially focus only on test-series functionality, but the architecture must support adding full online courses later without major restructuring.

Courses should appear in the student portal as "Coming Soon" initially.

The platform must be mobile-responsive and should work well as a PWA. A native mobile application may be developed later, so design the backend as reusable REST APIs.

Do not build microservices. Use a modular monolithic architecture.

---

## 2. User Roles

There are three roles:

### SUPER_ADMIN

Capabilities:

- manage the entire platform
- create/manage/deactivate teachers
- manage students
- manage exams
- manage syllabus hierarchy
- manage test series
- manage products
- view payments
- view enrollments
- view platform analytics
- view teacher activity
- publish/unpublish content
- access audit logs
- manage platform settings

### TEACHER

Capabilities:

- create questions manually
- edit questions
- upload PDF/DOCX/image question files
- use AI-assisted question extraction
- review extracted questions
- approve/reject/edit extracted questions
- categorize questions
- create tests
- create test series
- upload PDF study materials
- view student/test analytics
- use AI to generate question explanations/options/similar questions

Teachers must NOT have unrestricted platform-admin access.

### STUDENT

Capabilities:

- register/login
- purchase a test series
- see enrolled test series
- attend available tests
- see upcoming tests
- resume allowed attempts
- submit tests
- see scores
- see correct/wrong answers according to configured result rules
- see explanations
- see performance dashboard
- see strong/weak subjects, units, chapters and topics
- download/view authorized study materials
- see Courses section marked "Coming Soon"

---

## 3. Technology Stack

Use:

Frontend:
- Next.js
- TypeScript
- Tailwind CSS
- shadcn/ui
- responsive mobile-first design

Backend:
- Python
- FastAPI
- SQLAlchemy 2.x
- Pydantic
- Alembic migrations

Database:
- PostgreSQL
- Supabase PostgreSQL can be used in production

Authentication:
- Supabase Auth OR secure JWT-based authentication
- email/password
- Google login can be supported
- role-based authorization must also be enforced at backend level

Storage:
- Cloudflare R2-compatible object storage for PDFs/images

Payment:
- Razorpay
- backend webhook verification is mandatory
- never unlock purchases based only on frontend payment success

AI:
- create an abstraction layer such as LLMService
- initial provider: Gemini
- do NOT couple business logic directly to Gemini
- future providers should be replaceable

Deployment-ready for:
- frontend: Vercel
- backend: Render or similar managed container service
- database: Supabase
- storage: Cloudflare R2

Use Docker for local/backend deployment.

---

## 4. Project Architecture

Create a clean repository structure.

Suggested root:

/frontend
/backend
/docs
/scripts
/docker
README.md

Backend modules should include:

auth
users
roles
syllabus
questions
imports
tests
test_series
attempts
analytics
materials
products
payments
enrollments
ai
audit
settings

Do not put all logic into route files.

Use:

routers
services
repositories
models
schemas
dependencies

where appropriate.

---

## 5. TNPSC Syllabus Hierarchy

Create a flexible hierarchy:

Exam
→ Subject
→ Unit
→ Chapter
→ Topic

Example:

TNPSC Group IV
→ General Studies
→ Indian History
→ Chola Period
→ Administration

Every question should be mapped to appropriate syllabus metadata.

Questions may optionally have multiple relevant topic tags if needed.

---

## 6. Question Bank

This is one of the core modules.

Question entity should support fields such as:

id
question_text
language
question_type
option_a
option_b
option_c
option_d
correct_answer
explanation
exam_id
subject_id
unit_id
chapter_id
topic_id
difficulty
source
created_by
created_at
updated_at
status
review_status
ai_generated
import_batch_id

Supported initial question type:

- single-choice MCQ

Design so more types can be added later.

Question status examples:

DRAFT
UNDER_REVIEW
APPROVED
PUBLISHED
ARCHIVED

---

## 7. Manual Question Creation

Teacher should have a form for:

Question
Option A
Option B
Option C
Option D
Correct Answer
Explanation
Exam
Subject
Unit
Chapter
Topic
Difficulty
Source

Tamil Unicode must work correctly throughout the system.

Teacher must be able to preview before saving.

---

## 8. AI-Assisted Question Import

This is an important feature.

Teacher should be able to upload:

- DOCX
- digital PDF
- scanned PDF
- JPG
- PNG

The system should detect the best extraction path.

### DOCX

Do not use OCR.

Extract text using python-docx or equivalent.

### Digital PDF

First try native text extraction using PyMuPDF or equivalent.

Do not run OCR if good embedded text exists.

### Scanned PDF / image

Use OCR/vision processing.

### Handwritten Tamil

Use multimodal AI such as Gemini vision/document understanding.

Do not assume handwritten recognition will be perfect.

All AI/OCR results must go through teacher review.

Required pipeline:

Upload
→ store original file
→ create import batch
→ extract text/content
→ send structured extraction prompt
→ generate normalized JSON
→ validate JSON
→ create draft questions
→ teacher review
→ teacher edits if required
→ approve
→ insert approved questions into question bank

Never publish AI-extracted questions automatically.

---

## 9. Import Review Screen

Create a teacher review UI.

Each extracted question should display:

Question
Options
Detected answer
Explanation if detected
Syllabus classification
Warnings
Confidence indicator if available

Actions:

Approve
Edit
Reject

Also support:

Approve selected
Reject selected
Approve all valid questions

Flag missing fields clearly.

---

## 10. AI Service

Create an LLMService interface.

Possible methods:

extract_questions_from_document()
generate_question()
generate_options()
generate_explanation()
generate_similar_questions()
classify_question_topic()
estimate_difficulty()

Use structured JSON outputs wherever possible.

All AI calls must:

- have timeout handling
- retries with limits
- error handling
- logging
- usage/token logging
- request IDs

Never expose API keys to frontend.

---

## 11. Test Entity

A Test should support:

id
title
description
test_series_id
exam_id
subject_id
duration_minutes
total_marks
negative_marking
attempt_limit
available_from
available_until
publish_status
result_release_type
randomize_questions
randomize_options
created_by
created_at

Test should contain selected questions.

Support:

chapter test
unit test
combined test
full mock test

---

## 12. Test Series

Test Series is the main commercial product.

Example:

TNPSC Group IV Test Series 2027

Contains:

Chapter Tests
Unit Tests
Combined Tests
Full Mock Tests

Fields:

id
title
description
exam_id
price
original_price
status
validity_days
start_date
end_date
thumbnail
created_by

Students purchase/enroll in the Test Series.

They should not need to purchase a Course.

---

## 13. Products and Enrollment

Do not tightly couple purchases only to test series.

Create generalized product architecture for future expansion.

Product types:

TEST_SERIES
COURSE
BUNDLE

Initially only TEST_SERIES is active.

COURSE should exist architecturally but student-facing UI should display it as "Coming Soon".

Suggested entities:

products
enrollments
payments

Enrollment should reference:

user
product
payment
status
start_date
end_date

---

## 14. Test Attempt Engine

This module must be reliable.

Create:

test_attempts
student_answers

Test attempt should store:

student_id
test_id
started_at
submitted_at
expires_at
status
score
correct_count
wrong_count
unanswered_count
percentage
time_taken

Student answers should store:

attempt_id
question_id
selected_answer
is_correct
marks_awarded
time_spent_seconds
answered_at

Do NOT store only final score.

Store question-level performance because analytics depends on it.

---

## 15. Test Behaviour

When student starts a test:

- backend verifies enrollment
- backend verifies availability
- backend verifies attempt limit
- backend creates attempt
- backend determines expiry time
- questions are returned securely

Timer should run on client, but server must remain authoritative about expiry.

Implement periodic autosave.

Handle:

- browser refresh
- temporary internet loss
- duplicate submissions
- attempt timeout
- user reopening test
- expired session

Final submission must be idempotent.

---

## 16. Security for Tests

Do not send the correct answers to frontend before submission/result release.

Correct answers should remain server-side.

Protect APIs from students querying unauthorized tests.

Ensure students cannot access another student's attempt.

Use backend authorization for every protected operation.

Implement rate limiting where useful.

---

## 17. Result System

After submission, according to configuration, show:

score
percentage
correct
wrong
unanswered
rank if applicable
time taken
topic analysis

Question review may show:

student answer
correct answer
explanation

Result visibility should be configurable:

IMMEDIATE
AFTER_TEST_WINDOW
MANUAL_RELEASE

---

## 18. Student Analytics Dashboard

This is a key feature.

Show:

Tests completed
Tests pending
Total questions attempted
Correct answers
Wrong answers
Accuracy
Average score
Best score
Recent performance trend

Create hierarchical analytics:

Exam
Subject
Unit
Chapter
Topic

Example:

General Tamil: 82%
History: 71%
Polity: 61%
Geography: 48%
Aptitude: 39%

Show:

Strong areas
Average areas
Weak areas

Weak-topic calculation should initially use deterministic backend rules, not AI.

Example configurable rule:

accuracy >= 75% → STRONG
50–74.99% → AVERAGE
< 50% → WEAK

Also consider minimum attempt count before classifying.

Create trend charts for:

score over time
accuracy over time
topic performance

---

## 19. Teacher Analytics

Teacher dashboard should show:

number of students
number of tests
test completion rate
average score
highest/lowest score
question difficulty statistics
questions most frequently answered incorrectly
topic-level student weakness
test-level performance

This can help teachers decide what areas to revise.

---

## 20. Question Statistics

Maintain statistics such as:

attempt_count
correct_count
wrong_count
accuracy_percentage
average_time_seconds

Do not necessarily update heavy aggregate calculations synchronously for every request if it becomes expensive.

Design so background aggregation can be added later.

---

## 21. Study Materials

Allow teachers/admins to upload:

PDF
image

Materials can belong to:

Test Series
Subject
Unit
Chapter
Topic

Store files in Cloudflare R2.

Database stores metadata and object path.

Use secure/signed URLs when required.

Students must only access materials belonging to products they are enrolled in.

---

## 22. Courses – Future Module

Design database/interfaces now but do not fully activate Courses in V1.

Student UI should display:

Courses
"Coming Soon"

Future course hierarchy:

Course
→ Module
→ Chapter
→ Content Items

Content item types:

VIDEO
PDF
LINK
ASSIGNMENT
ASSESSMENT
TEXT

Video must be an external link only.

Possible sources:

Zoom recording
Microsoft Teams recording
YouTube
Google Drive
other secure URL

Do not implement video hosting or streaming.

Future course assessments must reuse the existing Question Bank/Test Engine where possible.

Course assessments and commercial Test Series should remain logically separate.

---

## 23. Payments

Integrate Razorpay.

Required flow:

Student selects Test Series
→ create Razorpay order on backend
→ student completes payment
→ Razorpay webhook hits backend
→ verify signature
→ create/update payment record
→ create enrollment
→ unlock Test Series

Handle:

SUCCESS
FAILED
PENDING
REFUNDED

Webhooks must be idempotent.

Store provider transaction IDs.

Never trust frontend payment status alone.

---

## 24. Admin Portal

Build dashboard pages for:

Users
Teachers
Students
Exam masters
Subjects
Units
Chapters
Topics
Question Bank
Question Imports
Tests
Test Series
Study Materials
Products
Payments
Enrollments
Analytics
Audit Logs
Settings

Add filters, pagination and search.

---

## 25. Student UI

Primary navigation:

Home
Test Series
My Tests
Study Materials
Performance
Courses
Profile

Courses should display Coming Soon.

Student homepage should include:

Continue Test if an active attempt exists
Upcoming Tests
Available Tests
Recent Results
Performance Snapshot
Strongest Topic
Weakest Topic

Design for mobile first.

---

## 26. Teacher UI

Teacher navigation:

Dashboard
Questions
Import Questions
Tests
Test Series
Materials
Students
Analytics
AI Tools

Question import must be easy for non-technical teachers.

---

## 27. Language

The primary content language is Tamil.

The interface should support Tamil Unicode everywhere.

Architecture should also support English in future.

Avoid forcing literal translated Tamil for technical UI terms if commonly understood English labels are more natural.

Use proper UTF-8 handling throughout frontend, backend and database.

---

## 28. Notifications

Design notification infrastructure for:

test published
upcoming test
payment success
result released

Initial implementation may support:

in-app notification

Design interfaces so email/push can be added later.

---

## 29. Audit Logging

Track important actions:

teacher creates question
teacher edits question
question approved
question deleted/archived
test published
payment status changed
admin role changes

Audit log should include:

actor
action
entity_type
entity_id
timestamp
metadata

---

## 30. Database Requirements

Create proper PostgreSQL schema.

Use:

foreign keys
indexes
unique constraints
timestamps
soft deletion where appropriate

Create Alembic migrations.

Avoid storing important structured data as JSON unless there is a clear reason.

Provide an ER diagram in Mermaid inside /docs.

---

## 31. API Documentation

FastAPI should expose Swagger/OpenAPI.

Create consistent endpoint naming.

Examples:

/api/v1/auth
/api/v1/users
/api/v1/questions
/api/v1/imports
/api/v1/tests
/api/v1/test-series
/api/v1/attempts
/api/v1/analytics
/api/v1/materials
/api/v1/products
/api/v1/payments

Use versioned APIs.

---

## 32. Testing

Automated testing is mandatory.

Use pytest for backend.

Include unit/integration tests for:

authentication
role permissions
question CRUD
document import parsing
test creation
attempt creation
autosave
test expiry
duplicate submission
scoring
negative marking
result calculation
analytics
payment webhook verification
duplicate Razorpay webhook
enrollment
unauthorized access

Frontend should also have critical component/e2e tests where reasonable.

---

## 33. Reliability

Pay special attention to exam scenarios:

- student refreshes page
- internet temporarily disconnects
- student closes browser
- student submits twice
- backend receives repeated request
- test expires during submission
- payment webhook arrives multiple times

Design important operations to be idempotent.

---

## 34. Performance

Initial expected users:

10–100

Possible near-term growth:

1,000–1,500 students

Do not overengineer for 100,000 users.

But create indexes and pagination correctly.

Avoid N+1 queries.

Do not load thousands of questions unnecessarily.

Design the system so Redis/background workers can be added later without a rewrite.

---

## 35. Deployment

Provide:

Dockerfile
docker-compose.yml for development
.env.example

Environment variables must include:

DATABASE_URL
JWT/auth configuration
SUPABASE configuration
R2 credentials
GEMINI_API_KEY
RAZORPAY_KEY_ID
RAZORPAY_KEY_SECRET
RAZORPAY_WEBHOOK_SECRET
frontend/backend URLs

No secret should be committed to Git.

Create deployment documentation for:

Vercel frontend
Render backend
Supabase PostgreSQL
Cloudflare R2

Configure CORS correctly.

---

## 36. CI/CD

Create GitHub Actions for:

backend tests
frontend lint/typecheck
build verification

Deployment can later use provider GitHub integrations.

Do not automatically deploy if tests fail.

---

## 37. Documentation

Create these documents inside /docs:

01-product-requirements.md
02-system-architecture.md
03-database-design.md
04-api-design.md
05-role-permissions.md
06-test-engine-rules.md
07-question-import-pipeline.md
08-ai-integration.md
09-payment-flow.md
10-security.md
11-deployment.md
12-testing-strategy.md
13-future-courses-module.md

Also create a root README.md explaining local setup.

---

## 38. Important Development Rule

Do NOT attempt to generate the entire application in one uncontrolled step.

Work in phases.

Before implementation, first inspect the repository.

Then create or update the architecture documentation.

After that implement in this order:

Phase 1:
Project setup, database, authentication, roles.

Phase 2:
TNPSC syllabus hierarchy.

Phase 3:
Question Bank and manual question creation.

Phase 4:
DOCX/PDF/image import pipeline and teacher review.

Phase 5:
Test creation and Test Series.

Phase 6:
Student test-taking engine.

Phase 7:
Results and analytics.

Phase 8:
Study materials.

Phase 9:
Products, Razorpay and enrollments.

Phase 10:
Admin and teacher dashboards.

Phase 11:
AI-assisted teacher functions.

Phase 12:
Deployment, security hardening and automated tests.

Do not move to the next phase if the current phase has failing tests or architectural inconsistencies.

---

## 39. Coding Standards

Use:

type hints in Python
async patterns where appropriate
clear service boundaries
dependency injection
central error handling
structured logging
consistent API responses
frontend TypeScript strict mode

Avoid:

huge files
duplicate business logic
hard-coded secrets
hard-coded role checks everywhere
provider-specific code inside business modules
unnecessary abstractions
premature microservices

---

## 40. First Task

Do NOT immediately start generating every page.

First:

1. inspect the existing repository
2. create the complete architecture proposal
3. create the recommended folder structure
4. design the PostgreSQL schema
5. create Mermaid ER diagram
6. define role-permission matrix
7. define all primary API routes
8. identify important business rules
9. identify security risks
10. create the phased implementation plan

Save these documents under /docs.

Then summarize the proposed architecture and begin Phase 1 implementation.

While implementing, make reasonable engineering decisions independently instead of stopping for minor questions.

If a decision affects data integrity, payments, security, test scoring, or future architecture, document the decision before implementing it.

The final product should be maintainable by one technical founder with AI coding assistance and should remain inexpensive to operate for the first 10–1,500 students.