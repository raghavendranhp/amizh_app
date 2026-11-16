# Future courses design

V1 presents a student Courses navigation item and Coming Soon page. Products support a future COURSE or BUNDLE discriminator, with only TEST_SERIES purchasable in V1. Wait for a separate authorization before adding active course migrations or content delivery.

| Entity | Proposed interface |
| --- | --- |
| Course | Identity, title, status and product relationship |
| Module | Course FK, title and unique sibling order |
| Chapter | Module FK, title and unique sibling order |
| Content item | Chapter FK, kind and order; kind-specific content reference |
| Assessment assignment | Content item references a published assessment revision through the existing question bank and test engine |

Content types are VIDEO, PDF, LINK, ASSIGNMENT, ASSESSMENT and TEXT. VIDEO stores an authorized external HTTPS link such as a recording, with no video hosting. Add item-level access and completion where a future scope requires it. Course assessments use course enrollment as their access policy and remain distinct from the commercial Test Series catalog. Keep identifiers and policy boundaries compatible with future native API consumers.
