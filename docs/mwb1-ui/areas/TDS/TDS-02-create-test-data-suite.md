# TDS-02 Create test data suite

| | |
|---|---|
| Route | `/app/test-data-suites/create` |
| Reached from | TDS-01.E07 "Create Test Data Suite" |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/test-data-suites/create.js:17@6cb1672c`; form `mapping_workbench/frontend/src/sections/app/file-manager/file-collection-edit-form.js:28@6cb1672c` (shared with VMR, SPARQL and SHACL suites) |
| Images | `img/TDS-02.png`, `img/TDS-02-validation.png`, `img/TDS-02-created.png` |
| Capture | [`captures/TDS-02.json`](../../captures/TDS-02.json) |

![TDS-02](../../img/TDS-02.png)

## Purpose

Create an empty test data suite (title, description) and choose the mapping packages it belongs to.
Files are added afterwards (TDS-05, TDS-06) or through the row upload on TDS-01.

## Regions

Back link; card "Create Test Data Suite" with Title, Description and the "Mapping Packages" checkbox
list; action card with Create and Cancel.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| TDS-02.E01 | top | link | ← Test Data Suites | navigate | — | TDS-01 |
| TDS-02.E02 | form | text input `title` | Title * | required ("Title is required"), ≤ 255 (`file-collection-edit-form.js:78`); browser `required` also blocks submit | — | — |
| TDS-02.E03 | form | textarea `description` | Description | ≤ 2048 | — | — |
| TDS-02.E04 | form | checkbox | All Packages | toggles every package | — | — |
| TDS-02.E05 | form | checkbox (one per package) | Package eForms all subtypes, SDK v1.13, ePO 4.0.0 | sets `refers_to_mapping_package_ids` (create only) | — | — |
| TDS-02.E06 | actions | submit button | Create | validates, creates, toast "Test Data Suite created" | `POST /test_data_suites` (title, description, project, refers_to_mapping_package_ids) | TDS-01 `?id=<new>` |
| TDS-02.E07 | actions | link button | Cancel | navigate | — | TDS-01 |

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/TDS-02.png` | empty form, no package checked |
| validation | `img/TDS-02-validation.png` | Create with empty title: browser bubble "Please fill out this field." (native `required` fires before Yup) |
| created | `img/TDS-02-created.png` | "ZZ capture TDS suite" created (`POST` 201), back on TDS-01 with `?id=6b14176beb687b428af7e2ff` |

## Observations

- After create the user lands on the list, not on the new suite or its file manager; the `id`
  query parameter is ignored by TDS-01.
- The packages section shows only on create; package membership is later changed only with the
  bulk "To Packages" on TDS-01.

Check: 37 interactive nodes = 9 page + 28 shell.

Detail: the default capture lists 37 interactive nodes: 9 page nodes (back link, title, description,
2 checkbox labels + 2 checkboxes, Create, Cancel — matched to E01–E07) and 28 shell nodes (SHELL-01).
