# Requirements: SPQ (SPARQL test suites)

Derived from what SPQ-01…SPQ-08 do as built. Paths are under `mapping_workbench/`, at `@6cb1672c`.

| id | requirement | trace |
|---|---|---|
| REQ-SPQ-001 | The system shall keep, per project, SPARQL test suites: named collections (title, optional description, optional type CM Assertions / Integration Tests / Other) of SPARQL queries. | SPQ-02.E02–E04; `frontend/src/api/sparql-test-suites/index.js:13`; `backend/sparql_test_suite/models/entity.py:63` |
| REQ-SPQ-002 | The system shall list the project's SPARQL suites with title, linked mapping packages and creation time, searchable by title and sortable by title and creation time. | SPQ-01.E03, E08, E09; `frontend/src/sections/app/file-manager/file-collection-list-table.js:338` |
| REQ-SPQ-003 | The user shall be able to create a suite and, at creation, link it to any of the project's mapping packages. | SPQ-02.E05–E07; `backend/sparql_test_suite/services/api.py:36` |
| REQ-SPQ-004 | The user shall be able to change a suite's title, type and description. | SPQ-03.E02–E05 |
| REQ-SPQ-005 | The user shall be able to delete a suite; deleting it shall delete its queries and remove it from every mapping package. The list asks for confirmation; the view page does not. | SPQ-01.E16, SPQ-04.E04, SPQ-08.E04; `backend/sparql_test_suite/services/api.py:70` |
| REQ-SPQ-006 | The user shall be able to import SPARQL suites from ZIP archives. | SPQ-01.E04, E20; `POST /sparql_test_suites/tasks/import` |
| REQ-SPQ-007 | The user shall be able to link several selected suites to chosen mapping packages in one action. As built the action replaces each chosen package's list of SPARQL suites with the selection. | SPQ-01.E06, E10, E22–E23; `backend/mapping_package/services/link.py:49` |
| REQ-SPQ-008 | The suite named `cm_assertions` (the CM assertion suite) shall be excluded from manual package assignment and from the package form's suite selector. | SPQ-01.E10 (disabled); `frontend/src/pages/app/sparql-test-suites/index.js:64`; `frontend/src/api/sparql-test-suites/index.js:40` |
| REQ-SPQ-009 | The user shall be able to see the queries of a suite as a paged list (grid or list view) and open any of them. | SPQ-05.E05–E08, E14–E15; SPQ-01.E11, E17 |
| REQ-SPQ-010 | The user shall be able to add a query by writing it in a SPARQL editor with title, type (CM Assertion / Integration Test / Other), description, path, file name and format (RQ). | SPQ-06.E02–E10; `frontend/src/sections/app/file-manager/file-resource-edit-form.js:63` |
| REQ-SPQ-011 | The user shall be able to upload one or more query files into a suite, choosing format and type for the batch. | SPQ-05.E03, E10–E12; SPQ-01.E13; `frontend/src/sections/app/file-manager/file-uploader.js:46` |
| REQ-SPQ-012 | The user shall be able to edit a query's metadata and text, and delete a query (no confirmation as built). | SPQ-07.E02–E10; SPQ-05.E09c |
| REQ-SPQ-013 | A query shall carry, besides its text (`content`), the query the validator runs (`query`) and the CM rule source element it asserts (`cm_rule`: SDK element id, title, XPath, XPath condition). As built only `content` is visible or editable. | SPQ-07 "Which text the screen shows"; `backend/sparql_test_suite/models/entity.py:118` |
| REQ-SPQ-014 | The system shall generate one SPARQL assertion per assertable CM rule into the `cm_assertions` suite, with prefixes from the project namespaces; package processing regenerates them in the package state. | `mapping_workbench/backend/package_validator/services/sparql_cm_assertions.py:143`, `:283`; `backend/package_processor/services/mapping_package_processor.py:92` (no UI element in SPQ) |
| REQ-SPQ-015 | Field rules: suite title required, max 255; description max 2048; query title required, max 255; query format required; query type required (browser check). | SPQ-02.E02, SPQ-06.E02, E03, E07; `file-collection-edit-form.js:78`; `file-resource-edit-form.js:65` |

Elements not covered by a requirement (cosmetic or broken): SPQ-05.E09a "Copy Link" (no effect),
SPQ-08 (shows the suite instead of the query), SPQ-04.E02 / SPQ-08.E02 single "Details" tab.

Not required by the screens as built (noted, not derived): showing the CM rule of a query, showing or
editing the executed `query`, search inside a suite, a query view page.
