# ONT-03 Create ontology term

| | |
|---|---|
| Route | `/app/ontology-terms/create` |
| Reached from | no link in the UI (URL only); ONT-02 has no create button |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/ontology-terms/create.js:17@6cb1672c`; form `sections/app/ontology-term/edit-form.js:22@6cb1672c`; backend `ontology/entrypoints/api/routes.py:239@6cb1672c`, `ontology/services/api_for_terms.py:38@6cb1672c` |
| Images | [`img/ONT-03.png`](../../img/ONT-03.png), `ONT-03-empty-submit.png`, `ONT-03-type-menu.png`, `ONT-03-created.png` |
| Capture | [`captures/ONT-03.json`](../../captures/ONT-03.json) and one per state |

![ONT-03](../../img/ONT-03.png)

## Purpose

Add a term by hand (an IRI and its type) to the project, for a term that is not in any ontology
file.

## Regions

Back link; card "Create Ontology Term" with the form; action card (Create, Cancel).

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| ONT-03.E01 | top | link | ← Ontology Terms | navigate | — | ONT-02 |
| ONT-03.E02 | form | text input `term` | Term * | required, ≤ 255 (`edit-form.js:36-41`); the full IRI is expected, nothing checks it is one | — | — |
| ONT-03.E03 | form | select `type` | Type | empty, CLASS, PROPERTY (`api/ontology-terms/index.js:14`); empty is sent as `null` | — | /type-menu |
| ONT-03.E04 | actions | submit button | Create | validates, posts with the session project; toast "Ontology Term created"; **stays on the filled form** (no redirect, `edit-form.js:58`) | `POST /ontology/terms` `{term, type, project}` → 201 | — |
| ONT-03.E05 | actions | link | Cancel | navigate | — | ONT-02 |

The backend computes `short_term` from the project namespaces on create
(`api_for_terms.py:40`); the created ZZ term got `zzcapture:Thing` because the ZZ namespace had
just been created.

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/ONT-03.png` | empty form |
| empty-submit | `img/ONT-03-empty-submit.png` | the browser's "Please fill out this field." on Term (native `required` fires before Yup) |
| type-menu | `img/ONT-03-type-menu.png` | the Type list: (blank), CLASS, PROPERTY |
| created | `img/ONT-03-created.png` | after creating `http://example.com/zzcapture#Thing` / CLASS: toast, form still filled; `POST /ontology/terms` 201 |

## Observations

- Not reachable from the UI (ONT-02 has no create action).
- After Create the form stays filled and gives no link to the new term; a second click posts the
  same term again (not tried).
- The ZZ term was later deleted from ONT-05.

## Check

Check: 34 interactive nodes = 6 page + 28 shell.

Default capture: 34 interactive nodes = 6 page nodes (E01, E02, E03 as combobox + its hidden input,
E04, E05), all matched, + 28 shell nodes (SHELL-01).
