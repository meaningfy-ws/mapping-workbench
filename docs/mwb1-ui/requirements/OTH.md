# Requirements: OTH (OTH-01 … OTH-07)

Only what is usable gives a requirement. Of OTH-01–07 only OTH-04 works with real data.

| id | requirement | trace |
|---|---|---|
| REQ-OTH-001 | The system shall show the session project's structural elements (fields and nodes) as a collapsible tree, each node labelled with its identifier and relative XPath. | OTH-04.E02; `mapping_workbench/frontend/src/sections/app/tree-view/tree-view.js:25@6cb1672c`; API `GET /fields_registry/elements_tree?project=…` (same need as the FN tree view, `/app/fields-and-nodes/tree-view`) |

Not derived: OTH-01–03 (template customer pages with fake data and a fake save) and OTH-05–07
(Fluree experiments against a database MWB does not run or use).
