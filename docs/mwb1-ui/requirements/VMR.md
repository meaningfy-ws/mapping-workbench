# Requirements: VMR (value mapping resources)

Derived from what VMR-01…VMR-08 do as built. Paths under `mapping_workbench/frontend/src/` unless
they start with `mapping_workbench/backend/`; all at `@6cb1672c`.

| id | requirement | trace |
|---|---|---|
| REQ-VMR-001 | The system shall let a user keep value-mapping resources (lookup files used by the technical mappings) of the session project in named collections. | VMR-01; `api/resource-collections/index.js:3`; HOME-01 step 10 |
| REQ-VMR-002 | The system shall provide a default collection for each imported package ("Default"). | VMR-01 default state; `api/resource-collections/index.js:17` (`DEFAULT_RESOURCES_COLLECTION_NAME`) |
| REQ-VMR-003 | The system shall list collections with title, including mapping packages and creation time; filter by title; sort; page. | VMR-01.E03, E07, E16; `sections/app/file-manager/file-collection-list-table.js:235` |
| REQ-VMR-004 | The system shall let a user expand a collection in the list to see its description and files, and open a file. | VMR-01.E09, E15; `file-collection-list-table.js:141` |
| REQ-VMR-005 | The system shall let a user create a collection with a required title (≤ 255), a description (≤ 2048) and its mapping packages, and edit title and description later. | VMR-02.E02–E06; VMR-03.E02–E04; `sections/app/file-manager/file-collection-edit-form.js:78` |
| REQ-VMR-006 | The system shall let a user assign selected collections to mapping packages in one action. | VMR-01.E05; `sections/app/mapping-package/components/mapping-packages-bulk-assigner.js:30` |
| REQ-VMR-007 | The system shall let a user delete a collection after confirmation. | VMR-01.E14; `components/app/list/list-file-collection-actions.js:40`; VMR-04.E04 (broken, FIND) |
| REQ-VMR-008 | The system shall let a user manage the files of a collection as cards or rows with server-side paging. | VMR-05.E05, E11; `pages/app/value-mapping-resources/[id]/resource-manager/index.js:104` |
| REQ-VMR-009 | The system shall let a user upload several files into a collection at once, choosing their format (CSV or JSON). | VMR-05.E01; VMR-01.E11; `sections/app/file-manager/file-uploader.js:46`; `api/resource-collections/file-resources/index.js:12` |
| REQ-VMR-010 | The system shall let a user create a file from typed content or a chosen file, with title (required), description, path list, file name and format (required). | VMR-06.E02–E09; `sections/app/file-manager/file-resource-edit-form.js:63` |
| REQ-VMR-011 | The system shall let a user edit a file's metadata and content in a syntax-highlighted editor (CSV, JSON). | VMR-07.E02–E09; `file-resource-edit-form.js:249` |
| REQ-VMR-012 | The system shall let a user delete a single file (with confirmation). | VMR-05.E10 (no confirmation, FIND); `sections/app/file-manager/item-list-card.js:31` |
| REQ-VMR-013 | The value-mapping resources of a package shall be available to that package's processing (transformation). | `mapping_workbench/frontend/src/api/resource-collections/index.js:12` (`MAPPING_PACKAGE_LINK_FIELD`); package processing (PKG) |

Not derived: VMR-04/VMR-08 view pages (unreachable, broken), Copy Link (no-op), the unused
`ItemDrawer`, the XML format the HOME guide mentions but the UI does not offer.

Coverage: every VMR element is covered above, except navigation-only elements (back links,
breadcrumbs, tabs, Cancel; see `breadboards/VMR.md`) and the VMR-04/VMR-08 buttons (broken pages).
