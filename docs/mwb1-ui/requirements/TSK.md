# Requirements: TSK

Derived from what the task screens do as built (`6cb1672c`). Frontend paths relative to
`mapping_workbench/frontend/src/`, backend paths to `mapping_workbench/backend/`.

| id | requirement | trace |
|---|---|---|
| REQ-TSK-001 | The system shall list the background tasks with name, creation, start and finish times, the user who started them, duration and status (queued, running, finished, timeout, failed, cancelled). | TSK-01 table; `sections/app/tasks/list-table.js:110@6cb1672c`; API `GET /task_manager` (API-TASK-MANAGER-01) |
| REQ-TSK-002 | The system shall let a user filter and sort the task list and refresh it on demand. | TSK-01.E02, E03, E05 |
| REQ-TSK-003 | For a task that failed or produced warnings, the system shall show the error message and the warnings grouped by type with their counts. | TSK-01.E06; `list-table.js:246@6cb1672c` |
| REQ-TSK-004 | For a task that reports progress, the system shall show its actions and steps with the status of each step. | TSK-01.E07; `sections/app/tasks/task-actions.js:111@6cb1672c` |
| REQ-TSK-005 | The system shall let a user cancel a queued or running task. | TSK-01.E09; API `POST /task_manager/cancel/{task_id}` |
| REQ-TSK-006 | The system shall let a user remove one task, or all tasks, from the list. | TSK-01.E10, E04; API `DELETE /task_manager/delete/{task_id}`, `/task_manager/delete_all` |
| REQ-TSK-007 | A task shall be stopped as timed out when it runs longer than the configured timeout (default 7200 s). | `mapping_workbench/backend/task_manager/adapters/task_manager.py:45@6cb1672c`; config `MW_TASK_TIMEOUT` |
| REQ-TSK-008 | The system shall let a user start, for the session project, the generation of SPARQL ASK assertion queries from the CM rules, optionally removing the existing ones first. | TSK-02.E03, E04; `tasks/services/tasks.py:25@6cb1672c` |
| REQ-TSK-009 | The system shall let a user re-validate the ontology terms used in CM rules, for the session project or for all projects. | TSK-03.E02–E04; `conceptual_mapping_rule/services/api.py:156@6cb1672c` |
| REQ-TSK-010 | The system shall let a user transform all test data of the session project with the project's triple maps. | TSK-04.E03; `test_data_suite/services/transform_test_data.py:187@6cb1672c` |

Not derived: the task list lives only in the backend's memory and is shared by all users; delete and
cancel act without confirmation; TSK-02..04 are unlinked duplicates of launchers in CM and TDS.
