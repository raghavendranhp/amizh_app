# Roles and object scope

Backend policies enforce every privileged operation. Public registration can create only a student account. Roles cannot be changed through self-service profile fields. Super-admin bootstrap is an explicit controlled operator action. Prevent deactivation of the last active super admin.

| Capability | Student | Teacher | Super admin |
| --- | --- | --- | --- |
| Profile | Own | Own | Own; scoped account administration |
| Manage students, provision/deactivate teachers | — | — | Yes |
| Read exam taxonomy | Via eligible student views | Yes | Yes |
| Create or change taxonomy | — | — | Yes |
| Manage questions, draft tests/series, uploads and import review | — | Own or explicitly assigned | Yes |
| Approve candidates into question bank | — | Authorized batch scope | Yes |
| Publish/unpublish and release results | — | — | Yes |
| Catalog, payment and enrollment | Published catalog and own records | — | Manage catalog, grants, review payments |
| Start, resume, submit and view released results | Own attempts, subject to start and continuation rules | — | Support via audited operational metadata only |
| Study material downloads | Product entitlement | Assigned material scope | Yes |
| Analytics and notifications | Own | Assigned series metrics; limited student data | Platform analytics and own notifications |
| Audit, settings and AI | — | Own/scoped AI drafts | Audit/settings; scoped staff tools |

V1 defaults to author ownership and explicit assignment when collaboration is needed. Staff membership uses a relational assignment scoped to the series where supported. A teacher can see only students with enrollment in a series the teacher is assigned to, returning only fields needed for teaching. Import review and question approval are distinct from publication. Super Admins may explicitly invalidate an active attempt for security with a required reason and audit record. Deny access to out-of-scope opaque IDs without confirming they exist.
