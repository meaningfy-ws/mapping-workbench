# CM-08 Task: generate CM assertions queries

| | |
|---|---|
| Route | `/app/conceptual-mapping-rules/tasks/generate-cm-assertions-queries` |
| Reached from | CM-01.E11 "Generate CM Assertions Queries" |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/conceptual-mapping-rules/tasks/generate-cm-assertions-queries.js:30@6cb1672c`; API `api/conceptual-mapping-rules/index.js:60@6cb1672c`; backend route `conceptual_mapping_rule/entrypoints/api/routes.py:156@6cb1672c`, task `tasks/services/tasks.py:25@6cb1672c`, generator `package_validator/services/sparql_cm_assertions.py:143@6cb1672c`, cleanup `:262` |
| Images | `img/CM-08.png`, `img/CM-08-cleanup-checked.png` |
| Capture | `captures/CM-08.json` |

![CM-08](../../img/CM-08.png)

## Purpose

Start the background task that writes one SPARQL ASK query per CM rule (from its class and property
paths) into the project's SPARQL test suite `cm_assertions`, so that processing a package can check
transformed data against the conceptual mapping. HOME-01 step 11 describes this step.

## Regions

1. Title "Conceptual Mapping Rules", breadcrumb App › Conceptual Mapping Rules › Generate CM Assertions Queries.
2. Task heading "Generate CM Assertions Queries".
3. Option box: Cleanup checkbox.
4. Run button.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| CM-08.E01 | breadcrumb | link | App | navigate | — | HOME-01 |
| CM-08.E02 | breadcrumb | link | Conceptual Mapping Rules | navigate | — | CM-01 |
| CM-08.E03 | options | checkbox | Cleanup | sends `cleanup: true` when ticked; **has no effect** — the task always cleans up (FIND-124) | — | `img/CM-08-cleanup-checked.png` |
| CM-08.E04 | actions | button `#run_button` | Run | starts the task at once, **no confirmation**; toast "<task name> successfully started."; disabled while the request runs | POST `/conceptual_mapping_rules/tasks/generate_cm_assertions_queries` `{project, cleanup?}` (API-CONCEPTUAL-MAPPING-RULES-07) → task "Generate CM assertions queries" | stays; task visible in `/app/tasks` |

E04 was **not clicked** (brief rule 3; it would overwrite the 917 imported queries).

What Run does, from the code: `generate_cm_assertions_queries` (`tasks/services/tasks.py:25`) calls
`clean_sparql_cm_assertions_queries_for_project` if `cleanup` is set, then
`generate_and_save_cm_assertions_queries(project_id=…)`, whose own `cleanup` parameter defaults to
`True` (`sparql_cm_assertions.py:145`, `:153`). So every run first **deletes every query in the
project's `cm_assertions` suite** (`:268–272`; today the 917 queries imported with the package),
then generates new ones from the current rules, named `<sdk_element_id>_<sort_order>`
(`:280`). Rules without `sort_order` (created in the UI) produce `…_None` names (FIND-129). The
generated queries are not linked back to the rules' `sparql_assertions`.

API calls on load: shell only.

Check: 32 interactive nodes = 4 page + 28 shell.

Detail (phase 3): 32 interactive nodes: 4 page nodes (E01–E04), 28 shell nodes.

## States

| State | Image | Notes |
|---|---|---|
| default | `img/CM-08.png` | Cleanup unticked. |
| Cleanup ticked | `img/CM-08-cleanup-checked.png` | before Run (not run). |
| running / started | — | not captured (would start the task). From the code: Run disabled, top progress bar, toast. |

## Observations

- A destructive, project-wide action with no confirmation and no description of what it replaces
  (FIND-124); the Cleanup checkbox suggests that leaving it unticked keeps the existing queries, which
  is false.
- There is no scope option (package, rule selection): it always regenerates for all rules of the
  project. The mapping package processor regenerates CM assertions per package state as well
  (`sparql_cm_assertions.py:283`), so this page and package processing overlap (see PKG and
  FIND-016).
- `nProgress.done()` is called right after the request is sent, not when it ends
  (`generate-cm-assertions-queries.js:61`), so the progress bar stops before the toast.
