# TDS-03 Edit test data suite

| | |
|---|---|
| Route | `/app/test-data-suites/[id]/edit` |
| Reached from | TDS-01.E17 (row menu Edit); TDS-04.E03, TDS-08.E03 (Edit) |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/test-data-suites/[id]/edit.js:20@6cb1672c`; form `mapping_workbench/frontend/src/sections/app/file-manager/file-collection-edit-form.js:28@6cb1672c` |
| Images | `img/TDS-03.png` (suite `sampling_eforms_all_can-1.13`), `img/TDS-03-updated.png` (ZZ suite) |
| Capture | [`captures/TDS-03.json`](../../captures/TDS-03.json) |

![TDS-03](../../img/TDS-03.png)

## Purpose

Rename a suite or change its description, and open its file manager.

## Regions

Back link; header (suite title, id chip); card "Edit Test Data Suite" (Title, Description); action
card (Update, Resources, Cancel).

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| TDS-03.E01 | top | link | ← Test Data Suites | navigate | — | TDS-01 |
| TDS-03.E02 | form | text input `title` | Title * | required, ≤ 255 | — | — |
| TDS-03.E03 | form | textarea `description` | Description | ≤ 2048 | — | — |
| TDS-03.E04 | actions | submit button | Update | saves, toast "Test Data Suite updated", stays | `PATCH /test_data_suites/{id}` | TDS-03 |
| TDS-03.E05 | actions | button | Resources | navigate (the only way to the file manager from the suite pages) | — | TDS-05 |
| TDS-03.E06 | actions | link button | Cancel | navigate | — | TDS-01 |

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/TDS-03.png` | real suite, read only (not saved) |
| updated | `img/TDS-03-updated.png` | ZZ suite description changed; `PATCH` 200, page stays |

On load: `GET /test_data_suites/{id}`.

## Observations

- Hooks are called after early returns (`edit.js:22–33`); React logs "change in the order of Hooks"
  on every load (console of `captures/TDS-03.json`). Same in TDS-04 and TDS-08, and the VMR copies.
- Package membership cannot be edited here (create only).

Check: 34 interactive nodes = 6 page + 28 shell.

Detail: the default capture lists 34 interactive nodes: 6 page nodes (E01–E06, all matched) and 28
shell nodes (SHELL-01).
