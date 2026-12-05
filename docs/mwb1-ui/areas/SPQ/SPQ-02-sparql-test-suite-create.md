# SPQ-02 Create SPARQL test suite

| | |
|---|---|
| Route | `/app/sparql-test-suites/create` |
| Reached from | SPQ-01.E05 |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/sparql-test-suites/create.js:18@6cb1672c`; form `mapping_workbench/frontend/src/sections/app/file-manager/file-collection-edit-form.js:28@6cb1672c` (shared with SPQ-03, SHC-02, SHC-03, TDS and VMR) |
| Images | `img/SPQ-02.png`, `img/SPQ-02-empty-submit.png`, `img/SPQ-02-type-menu.png`, `img/SPQ-02-created.png` |
| Capture | [`captures/SPQ-02.json`](../../captures/SPQ-02.json) and one per state |

![SPQ-02](../../img/SPQ-02.png)

## Purpose

Create an empty SPARQL test suite (title, type, description) and optionally link it to mapping
packages at once. Queries are added afterwards in the resource manager (SPQ-05).

## Regions

1. **Back link** "SPARQL Test Suites".
2. **Card "Create SPARQL Test Suite"**: Title, Type, Description, "Mapping Packages" checkbox list.
3. **Action card**: Create, Cancel.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| SPQ-02.E01 | Header | link | ← SPARQL Test Suites | navigate | — | SPQ-01 |
| SPQ-02.E02 | Form | text field | Title * | Yup: string, max 255, required ("Title is required"); also HTML `required`, so the browser bubble "Please fill out this field." shows first (`file-collection-edit-form.js:78`) | — | — |
| SPQ-02.E03 | Form | select | Type | empty, "CM Assertions" (`cm_assertion`), "Integration Tests" (`integration_test`), "Other" (`other`) (`api/sparql-test-suites/index.js:13`); optional | — | SPQ-02/type-menu |
| SPQ-02.E04 | Form | text area | Description | Yup max 2048; optional | — | — |
| SPQ-02.E05 | Form | checkbox | All Packages | ticks / unticks every package below | — | — |
| SPQ-02.E06 | Form | checkbox (one per package) | Package eForms all subtypes, SDK v1.13, ePO 4.0.0 | adds the package id to `refers_to_mapping_package_ids` | — | — |
| SPQ-02.E07 | Actions | submit button | Create | creates the suite with `project` = session project; on create the backend appends the new suite to each ticked package (`backend/sparql_test_suite/services/api.py:36`); toast "SPARQL Test Suite created"; navigates to the list | `POST /sparql_test_suites` | SPQ-01 (`?id=<new id>`) |
| SPQ-02.E08 | Actions | link button | Cancel | navigate | — | SPQ-01 |

E05/E06: the hidden `<input>` of the MUI select is listed as a separate node in the capture; it
belongs to E03.

Check: 39 interactive nodes = 11 page + 28 shell.

Detail (phase 3): 39 interactive nodes: 11 page nodes (E01–E08, plus the select's hidden input and
the two `<li>` wrappers of E05/E06), all matched; 28 shell nodes (SHELL-01).

## States

| State | Image | Notes |
|---|---|---|
| default | `img/SPQ-02.png` | empty form, no package ticked |
| empty-submit | `img/SPQ-02-empty-submit.png` | browser bubble "Please fill out this field." on Title (the Yup message is never reached) |
| type-menu | `img/SPQ-02-type-menu.png` | the Type options, with a blank first entry |
| created | `img/SPQ-02-created.png` | after Create with "ZZ capture SPARQL suite" (type Integration Tests): list with toast; `POST /sparql_test_suites` 201 |

## Observations

- Creating a suite with type "CM Assertions" is allowed; the type has no effect on the screens. The
  suite that package processing regenerates is found by its **title** `cm_assertions`, not by type
  (`backend/package_validator/services/sparql_cm_assertions.py:158` and `:289`).
- A suite created here can be titled `cm_assertions` too; nothing prevents a second suite with that
  title.
- Console: React warning "`value` prop on input should not be null" from the Type select (initial
  value `null`, `file-collection-edit-form.js:47`).
