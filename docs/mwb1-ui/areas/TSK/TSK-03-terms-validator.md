# TSK-03 Task: Terms Validator

| | |
|---|---|
| Route | `/app/tasks/terms_validator` |
| Reached from | nothing in the UI (URL only) |
| Roles | any logged-in, verified user |
| Source | `mapping_workbench/frontend/src/pages/app/tasks/terms_validator/index.js:33@6cb1672c`; backend `mapping_workbench/backend/tasks/entrypoints/api/routes.py:25@6cb1672c` (deprecated), `mapping_workbench/backend/tasks/services/tasks.py:12@6cb1672c`, `mapping_workbench/backend/conceptual_mapping_rule/services/api.py:156@6cb1672c` |
| Images | `img/TSK-03.png` |
| Capture | [`captures/TSK-03.json`](../../captures/TSK-03.json) |

![TSK-03](../../img/TSK-03.png)

## Purpose

Re-check the ontology terms used in conceptual mapping rules against the project's known terms and
store the result on each rule (its "terms validity"), for the session project or for all projects.

## Regions

1. **Shell** (SHELL-01).
2. **Title** "Activities", breadcrumb App › Activities › Terms Validator, heading.
3. **Scope box** "For ( ) Current ( ) All Project(s)".
4. **Run** button.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| TSK-03.E01 | title | link | App | navigate | — | HOME-01 |
| TSK-03.E02 | scope | radio `filter_project` | Current | the session project (default) | — | — |
| TSK-03.E03 | scope | radio `filter_project` | All | no project filter: every rule of every project | — | — |
| TSK-03.E04 | action | button `#run_button` | Run | starts the task; toast | `POST /tasks/terms_validator` body `{project}` or `{}` | task in TSK-01 |

Check: 32 interactive nodes = 4 page + 28 shell.

Detail (phase 3): the default capture lists 32 interactive nodes: 4 page nodes (E01–E04, all matched)
and 28 shell nodes (SHELL-01).

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/TSK-03.png` | Current selected, Run |

Run was not clicked.

## Observations

- "All" lets any user re-validate the rules of every project, including projects they do not work on.
- Not linked from the UI; the ontology area has its own term-validation route
  (`POST /ontology/tasks/terms_validator`, ONT area). Same leftover pattern as TSK-02.
- In this capture the shell showed no language flag and no help widget (rendering variance of the
  shell, not of this page).
