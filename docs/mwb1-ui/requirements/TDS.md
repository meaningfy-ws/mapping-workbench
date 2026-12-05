# Requirements: TDS (test data suites)

Derived from what TDS-01…TDS-09 do as built. Paths are under `mapping_workbench/frontend/src/` unless
they start with `mapping_workbench/backend/`; all at `@6cb1672c`. Where the built behaviour is broken,
the requirement states the intent and the finding is in the area report.

| id | requirement | trace |
|---|---|---|
| REQ-TDS-001 | The system shall let a user organise sample source files (XML, JSON) of the session project into named test data suites. | TDS-01; `api/test-data-suites/index.js:6`, `api/test-data-suites/file-resources/index.js:76` |
| REQ-TDS-002 | The system shall list the project's suites with title, the mapping packages that include each suite, and creation time; filter by title; sort by title or creation time; page the list. | TDS-01.E05, E10, E11, E21, E22; `pages/app/test-data-suites/index.js:76`, `sections/app/file-manager/test-data-collection-list-table.js:359` |
| REQ-TDS-003 | The system shall let a user expand a suite in the list to see its description and all its files, and open or delete each file from there (with confirmation). | TDS-01.E13, E19, E20; `test-data-collection-list-table.js:172` |
| REQ-TDS-004 | The system shall let a user import one or more suites from ZIP archives as a background task, reporting success or failure per archive. | TDS-01.E06, E23; `sections/app/file-manager/file-collection-uploader.js:19`; `POST /test_data_suites/tasks/import` |
| REQ-TDS-005 | The system shall let a user create a suite with a required title (≤ 255), an optional description (≤ 2048) and the mapping packages it belongs to. | TDS-02.E02–E06; `sections/app/file-manager/file-collection-edit-form.js:78`, `:195` |
| REQ-TDS-006 | The system shall let a user edit a suite's title and description. | TDS-03.E02–E04; `file-collection-edit-form.js:96` |
| REQ-TDS-007 | The system shall let a user assign one or more selected suites to mapping packages in one action. | TDS-01.E08, E25, E26; `sections/app/mapping-package/components/mapping-packages-bulk-assigner.js:30` |
| REQ-TDS-008 | The system shall let a user delete a suite, after confirmation, removing its files. | TDS-01.E18; TDS-04.E04 (no confirmation, FIND); `components/app/list/list-item-actions.js:42` |
| REQ-TDS-009 | The system shall let a user manage the files of one suite: see them as cards or rows, search them by title, page through **all** of them. | TDS-05.E05–E07, E13, E14 (paging broken past 25, FIND); `pages/app/test-data-suites/[id]/resource-manager/index.js:51` |
| REQ-TDS-010 | The system shall let a user upload several files into a suite at once, choosing their format (XML or JSON), each file up to 3 MB; the file name becomes the title. | TDS-05.E01, E15, E16; TDS-01.E15; `sections/app/file-manager/file-uploader.js:46` |
| REQ-TDS-011 | The system shall let a user create a file in a suite from typed content or a chosen file, with title (required), description, path list, file name, format (required), and identifier. | TDS-06.E02–E10; `sections/app/file-manager/file-resource-edit-form.js:63`; `pages/app/test-data-suites/[id]/resource-manager/create.js:20` |
| REQ-TDS-012 | The system shall let a user edit a file's metadata and XML content in a syntax-highlighted editor. | TDS-07.E02–E10, E16; `file-resource-edit-form.js:249` |
| REQ-TDS-013 | The system shall show, for each test data file, the RDF (Turtle) produced by its last transformation and the mapping package used. | TDS-07.E13, E15; `pages/app/test-data-suites/[id]/resource-manager/[fid]/edit.js:145`, `:197` |
| REQ-TDS-014 | The system shall let a user re-transform one file with a chosen mapping package when saving it. | TDS-07.E12, E13, E16; `edit.js:92`; `mapping_workbench/backend/test_data_suite/entrypoints/api/routes.py:255` |
| REQ-TDS-015 | The system shall let a user compare a file's input and output with those of an earlier transformation run, chosen by run date. | TDS-07.E07, E08, E14; `edit.js:120`; `GET /test_data_suites/file_resources/{id}/transform/history` |
| REQ-TDS-016 | The system shall let a user delete a single file from a suite (with confirmation). | TDS-05.E12 (no confirmation, FIND); TDS-01.E20; `sections/app/file-manager/item-list-card.js:31` |
| REQ-TDS-017 | The system shall let a user start a background task that transforms all test data of the project, and report that the task started. | TDS-09.E03; `pages/app/test-data-suites/tasks/transform-test-data.js:34`; `routes.py:311` |
| REQ-TDS-018 | Other screens (package state, validation reports) shall be able to link directly to a test data file's page. | TDS-07 "Reached from"; `sections/app/mapping-package/state/file-list.js:81`, `sections/app/xpath-validation-report/xpath-elements.js:95` |
| REQ-TDS-019 | Test data suites and files shall belong to the session project; every list and write is scoped to it. | `mapping_workbench/frontend/src/api/test-data-suites/index.js:37` (`isProjectResource`); `file-collection-edit-form.js:89`, `file-resource-edit-form.js:86` |

Not derived (built but not a requirement): TDS-08 file view (shows the suite; dead), Copy Link
(no-op), "View" of a suite (shows only title and description).

Coverage: every TDS element is covered above, except back links, breadcrumbs, tabs and Cancel
buttons (navigation, see `breadboards/TDS.md`) and the TDS-08 elements (dead page).
