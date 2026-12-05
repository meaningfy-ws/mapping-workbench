# Requirements: SHC (SHACL test suites)

Derived from what SHC-01…SHC-08 do as built. Paths are under `mapping_workbench/`, at `@6cb1672c`.

| id | requirement | trace |
|---|---|---|
| REQ-SHC-001 | The system shall keep, per project, SHACL test suites: named collections (title, optional description) of SHACL shape files in Turtle. | SHC-02.E02–E03; `frontend/src/api/shacl-test-suites/index.js:4`; `backend/shacl_test_suite/models/entity.py:78` |
| REQ-SHC-002 | The system shall list the project's SHACL suites with title, linked mapping packages and creation time, searchable by title and sortable. | SHC-01.E03, E08, E09 |
| REQ-SHC-003 | The user shall be able to create a suite and link it at creation to mapping packages. | SHC-02.E04–E06; `backend/shacl_test_suite/services/api.py:37` |
| REQ-SHC-004 | The user shall be able to change a suite's title and description. | SHC-03.E02–E04 |
| REQ-SHC-005 | The user shall be able to delete a suite with its shape files and package links (confirmed from the list, unconfirmed from the view page). | SHC-01.E16, SHC-04.E04, SHC-08.E04; `backend/shacl_test_suite/services/api.py` `delete_shacl_test_suite` |
| REQ-SHC-006 | The user shall be able to import SHACL suites from ZIP archives. | SHC-01.E04, E20; `POST /shacl_test_suites/tasks/import` |
| REQ-SHC-007 | The user shall be able to link selected suites to chosen mapping packages in one action (as built: replaces the package's SHACL suite list). | SHC-01.E06; `backend/mapping_package/services/link.py:49` |
| REQ-SHC-008 | The user shall be able to see a suite's shape files as a paged list and open any of them. | SHC-05.E05–E08, E10–E11; SHC-01.E11, E17 |
| REQ-SHC-009 | The user shall be able to add a shape file by writing Turtle in an editor (title, description, path, file name, format SHACL.TTL) or by uploading files. | SHC-06.E02–E09; SHC-05.E03 |
| REQ-SHC-010 | The user shall be able to edit a shape file's metadata and content, and delete it (no confirmation as built). | SHC-07.E02–E09; SHC-05.E09c |
| REQ-SHC-011 | The shape text the user edits (`content`) shall be the text used by SHACL validation of a package. | SHC-07.E07; `backend/package_validator/adapters/shacl_validator.py:70` |
| REQ-SHC-012 | Field rules: title required, max 255; description max 2048; format required. | SHC-02.E02, SHC-06.E02, E06 |

Elements not covered by a requirement (cosmetic or broken): SHC-05.E09a "Copy Link", SHC-08 (shows
the suite instead of the file), single "Details" tab of SHC-04/SHC-08.

The SHACL area shares every component with SPQ (see
[SPQ-05](../areas/SPQ/SPQ-05-sparql-resource-manager.md#the-shared-resource-manager-pattern)); the
only differences are: no suite Type, no file Type, format SHACL.TTL with Turtle highlighting, and no
protected suite.
