# Requirements: OTH (OTH-01 … OTH-31)

Only what is usable gives a requirement. Of OTH-01–31 only OTH-04 and OTH-31 work.

| id | requirement | trace |
|---|---|---|
| REQ-OTH-001 | The system shall show the session project's structural elements (fields and nodes) as a collapsible tree, each node labelled with its identifier and relative XPath. | OTH-04.E02; `mapping_workbench/frontend/src/sections/app/tree-view/tree-view.js:25@6cb1672c`; API `GET /fields_registry/elements_tree?project=…` (same need as the FN tree view, `/app/fields-and-nodes/tree-view`) |

| REQ-OTH-002 | The system shall tell a user who signs in before an administrator has verified their account that the account awaits verification, sign them out, and keep them out of the application until verified. | OTH-31.E01; `mapping_workbench/frontend/src/api/app/index.js:195@6cb1672c` (`authWithCheckUserIsVerified`), `mapping_workbench/frontend/src/pages/auth/unverified.js:12@6cb1672c` |

Not derived: OTH-01–03 (template customer pages with fake data and a fake save), OTH-05–07
(Fluree experiments against a database MWB does not run or use), OTH-08–20 (template component
gallery, crashes), OTH-21–30 (template Amplify/Auth0/Firebase/next-auth pages, blocked or crashing).
