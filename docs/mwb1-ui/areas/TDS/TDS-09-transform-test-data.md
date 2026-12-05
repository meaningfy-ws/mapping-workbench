# TDS-09 Transform test data (task)

| | |
|---|---|
| Route | `/app/test-data-suites/tasks/transform-test-data` |
| Reached from | nothing links here (`paths.app.test_data_suites.tasks.transform_test_data`, `paths.js:36`, is not used); URL only. A second page with the same task is `/app/tasks/transform_test_data` (`pages/app/tasks/transform_test_data/index.js`, other area) |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/test-data-suites/tasks/transform-test-data.js:26@6cb1672c`; API `mapping_workbench/frontend/src/api/test-data-suites/index.js:50@6cb1672c`; backend `mapping_workbench/backend/test_data_suite/entrypoints/api/routes.py:311@6cb1672c` |
| Images | `img/TDS-09.png` |
| Capture | [`captures/TDS-09.json`](../../captures/TDS-09.json) |

![TDS-09](../../img/TDS-09.png)

## Purpose

Start a background task that transforms **all test data of the session project** to RDF.

## Regions

Title "Test Data Suites", breadcrumb App • Test Data Suites • Transform Test Data; heading "Transform
Test Data"; Run button. No options, no description, no result area.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| TDS-09.E01 | breadcrumb | link | App | navigate | — | HOME-01 |
| TDS-09.E02 | breadcrumb | link | Test Data Suites | navigate | — | TDS-01 |
| TDS-09.E03 | body | button `#run_button` | Run | **starts at once, no confirmation**; toast "Running …", then "<task name> successfully started."; disabled while the request is in flight | `POST /test_data_suites/tasks/transform_test_data` `{project}` → task "Transform all test data task" (`task_transform_test_data` → `transform_test_data_for_project`) | stays; task visible in Process Monitor (TSK) |

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/TDS-09.png` | the only state captured; Run was **not** clicked (rule 3: a processing run is in progress) |

## Observations

- No confirm step exists, so "capture up to the confirm" is the default state.
- The page gives no scope (all suites, all files, which package?) and no link to the task's progress.
- Duplicate of the generic task page under `/app/tasks/…`; this one is orphaned.

Check: 31 interactive nodes = 3 page + 28 shell.

Detail: the default capture lists 31 interactive nodes: 3 page nodes (E01–E03, all matched) and 28
shell nodes (SHELL-01).
