# TSK-04 Task: Transform Test Data

| | |
|---|---|
| Route | `/app/tasks/transform_test_data` |
| Reached from | nothing in the UI (URL only) |
| Roles | any logged-in, verified user |
| Source | `mapping_workbench/frontend/src/pages/app/tasks/transform_test_data/index.js:33@6cb1672c`; backend `mapping_workbench/backend/tasks/entrypoints/api/routes.py:45@6cb1672c` (deprecated), `mapping_workbench/backend/test_data_suite/services/transform_test_data.py:187@6cb1672c` |
| Images | `img/TSK-04.png` |
| Capture | [`captures/TSK-04.json`](../../captures/TSK-04.json) |

![TSK-04](../../img/TSK-04.png)

## Purpose

Run the project's triple maps (RML) over every test data file of the session project and store the
RDF result of each file.

## Regions

1. **Shell** (SHELL-01).
2. **Title** "Activities", breadcrumb App › Activities › Transform Test Data, heading.
3. **Scope box** "For ( ) Current Project".
4. **Run** button.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| TSK-04.E01 | title | link | App | navigate | — | HOME-01 |
| TSK-04.E02 | scope | radio `filter_project` | Current | the session project (the only choice) | — | — |
| TSK-04.E03 | action | button `#run_button` | Run | starts the task; toast | `POST /tasks/transform_test_data` body `{project}` | task in TSK-01 |

Check: 31 interactive nodes = 3 page + 28 shell.

Detail (phase 3): the default capture lists 31 interactive nodes: 3 page nodes (E01–E03, all matched)
and 28 shell nodes (SHELL-01).

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/TSK-04.png` | Current selected, Run |

Run was not clicked.

## Observations

- Not linked from the UI; the test data area has its own page for the same task,
  `/app/test-data-suites/tasks/transform-test-data` (TDS area), calling
  `POST /test_data_suites/tasks/transform_test_data`. Same leftover pattern as TSK-02.
- The task transforms all test data of the project, whatever package the files belong to; package
  processing (PKG) transforms the package's data again.
