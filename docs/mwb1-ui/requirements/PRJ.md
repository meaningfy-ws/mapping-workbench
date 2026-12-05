# Requirements: PRJ

Derived from what the project screens do as built (`6cb1672c`). Each requirement cites the elements
and code it comes from. Frontend paths are relative to `mapping_workbench/frontend/src/`, backend
paths to `mapping_workbench/backend/`.

| id | requirement | trace |
|---|---|---|
| REQ-PRJ-001 | The system shall let a user list all projects with title, description, version and creation time, sortable on each of these columns and paged (5, 10, 25, 50 or all rows). | PRJ-01.E04, E12, E13; `sections/app/project/list-table.js:82@6cb1672c` |
| REQ-PRJ-002 | The system shall let a user filter the project list by text matched in the title or description. | PRJ-01.E02; `pages/app/projects/index.js:24@6cb1672c` |
| REQ-PRJ-003 | The system shall show which project is the user's session project in the project list. | PRJ-01 default (green pill); `list-table.js:101@6cb1672c` |
| REQ-PRJ-004 | The system shall let a user see a project's source schema and target ontology without leaving the list. | PRJ-01.E05; `list-table.js:170@6cb1672c` |
| REQ-PRJ-005 | The system shall let a user choose the session project; the choice is stored on the server for that user and every project-scoped page then shows that project's data. | PRJ-01.E07; SHELL-01.E22; `contexts/projects/projects-provider.js:42@6cb1672c`; API `POST /users/set_project_for_current_user_session` |
| REQ-PRJ-006 | The system shall let a user create a project with a unique, required title (≤ 255), an optional description (≤ 2048) and version (≤ 255), a source schema (title, description, version, type XML or XML (eForms)) and a target ontology (title, description, version, URI). | PRJ-02.E02–E12, E18; `sections/app/project/edit-form.js:147@6cb1672c`; `project/models/entity.py:67@6cb1672c` |
| REQ-PRJ-007 | When creating a project, the system shall let the user also create a default mapping package for it. | PRJ-02.E13; `edit-form.js:170@6cb1672c` |
| REQ-PRJ-008 | When creating an eForms project, the system shall let the user import the eForms SDK fields for one or more SDK versions (comma-separated) from a GitHub repository (default: the OP-TED eForms SDK), checking the versions before the project is created and reporting duplicates, invalid versions, versions missing from the repository and an invalid repository URL. | PRJ-02.E15–E17; `edit-form.js:124@6cb1672c`, `:95` |
| REQ-PRJ-009 | When creating an eForms project, the system shall let the user start the discovery of ontology terms and namespaces. | PRJ-02.E14; `edit-form.js:88@6cb1672c` (as built it targets the previous session project: finding) |
| REQ-PRJ-010 | After a project is created, the system shall make it the user's session project. | PRJ-02.E18; `edit-form.js:199@6cb1672c` |
| REQ-PRJ-011 | The system shall let a user change every descriptive field of a project after creation. | PRJ-03.E02–E13; API `PATCH /projects/{id}` |
| REQ-PRJ-012 | The system shall let a user read a project's details on a page of its own. | PRJ-04; `sections/app/project/basic-details.js:17@6cb1672c` |
| REQ-PRJ-013 | The system shall let a user delete a project after confirming. | PRJ-01.E11, PRJ-03.E14 (confirmed); PRJ-04.E04 (not confirmed: finding); API `DELETE /projects/{id}` |
| REQ-PRJ-014 | The system shall let a user remove a project's test data suites, SHACL and SPARQL suites and resource collections that no mapping package uses, as a background task. | PRJ-01.E08; `project/services/data.py:52@6cb1672c`; API `POST /projects/{id}/cleanup` |
| REQ-PRJ-015 | The system shall offer the project list to administrators from the project menu; any user can create a project and open the setup of the session project. | SHELL-01.E23, E24, E27 |

Not derived (behaviour as built that a requirement should not keep): deleting a project leaves its
data in the database (`project/services/api.py:70`); every verified user can list, edit, clean up
and delete every project, whatever the menu shows.
