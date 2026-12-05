# TSK-02 Task: Generate CM Assertions Queries

| | |
|---|---|
| Route | `/app/tasks/generate_cm_assertions_queries` |
| Reached from | nothing in the UI (no link to this route; URL only — see Observations) |
| Roles | any logged-in, verified user |
| Source | `mapping_workbench/frontend/src/pages/app/tasks/generate_cm_assertions_queries/index.js:33@6cb1672c`; backend `mapping_workbench/backend/tasks/entrypoints/api/routes.py:65@6cb1672c` (deprecated), `mapping_workbench/backend/tasks/services/tasks.py:25@6cb1672c` |
| Images | `img/TSK-02.png` |
| Capture | [`captures/TSK-02.json`](../../captures/TSK-02.json) |

![TSK-02](../../img/TSK-02.png)

## Purpose

Start, for the session project, the generation of SPARQL ASK queries ("CM assertions") from the
conceptual mapping rules: one query per rule, saved as files of the project's SPARQL test suite
`cm_assertions`, used later to validate transformed data.

## Regions

1. **Shell** (SHELL-01).
2. **Title** "Activities", breadcrumb App › Activities › Generate CM Assertions Queries, heading.
3. **Scope box** "For ( ) Current Project" — one radio, pre-selected.
4. **Option** "Cleanup" checkbox.
5. **Run** button.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| TSK-02.E01 | title | link | App | navigate | — | HOME-01 |
| TSK-02.E02 | scope | radio `filter_project` | Current | the session project (the only choice) | — | — |
| TSK-02.E03 | option | checkbox | Cleanup | sends `cleanup: true`: delete the existing CM assertion queries of the project first | — | — |
| TSK-02.E04 | action | button `#run_button` | Run | starts the task; toast "… successfully started."; disabled while the request runs | `POST /tasks/generate_cm_assertions_queries` body `{project, cleanup}` | task in TSK-01 |

Check: 32 interactive nodes = 4 page + 28 shell.

Detail (phase 3): the default capture lists 32 interactive nodes: 4 page nodes (E01–E04, all matched)
and 28 shell nodes (SHELL-01).

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/TSK-02.png` | Current selected, Cleanup unticked, Run |

Run was not clicked (rule 3 of the brief). No other state exists on the page.

## Observations

- **The Cleanup option has no effect**: the task calls `generate_and_save_cm_assertions_queries`
  without passing `cleanup`, and that function cleans by default (`cleanup: bool = True`,
  `backend/package_validator/services/sparql_cm_assertions.py:145`), so existing assertion queries
  are always deleted and regenerated (finding).
- The route is not linked from anywhere; the CM overview links to a twin page,
  `/app/conceptual-mapping-rules/tasks/generate-cm-assertions-queries` (CM area), which calls
  `POST /conceptual_mapping_rules/tasks/generate_cm_assertions_queries`. The `/tasks/*` backend
  routes used here are marked deprecated. TSK-02..04 look like leftovers of an earlier "Tasks" menu
  (finding, dead-end).
- The scope box offers a single radio, so there is nothing to choose; the page title is
  "Activities" although the page starts one task.
- Package processing (PKG) also regenerates these queries (FIND-016).
