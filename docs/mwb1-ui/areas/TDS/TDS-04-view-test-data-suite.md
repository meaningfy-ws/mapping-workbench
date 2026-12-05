# TDS-04 View test data suite

| | |
|---|---|
| Route | `/app/test-data-suites/[id]/view` |
| Reached from | TDS-01.E16 (row menu View) |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/test-data-suites/[id]/view.js:28@6cb1672c`; details `mapping_workbench/frontend/src/sections/app/file-manager/file-collection-basic-details.js:19@6cb1672c` |
| Images | `img/TDS-04.png` |
| Capture | [`captures/TDS-04.json`](../../captures/TDS-04.json) |

![TDS-04](../../img/TDS-04.png)

## Purpose

Read a suite's title and description, then edit or delete it.

## Regions

Back link; header (title, id chip); one tab "Details"; card "Basic Details" (Title, Description);
action card (Edit, Delete).

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| TDS-04.E01 | top | link | ← Test Data Suites | navigate | — | TDS-01 |
| TDS-04.E02 | tabs | tab | Details | the only tab | — | — |
| TDS-04.E03 | actions | button `#edit_button` | Edit | navigate | — | TDS-03 |
| TDS-04.E04 | actions | button `#delete_button` | Delete | deletes the suite **without confirmation**, then goes to the list (`file-collection-basic-details.js:59`) | `DELETE /test_data_suites/{id}` (not run on real data; proven on TDS-08) | TDS-01 |

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/TDS-04.png` | `sampling_eforms_all_can-1.13`, empty description |

## Observations

- The view shows nothing the list does not: no files, no package membership, no created date.
- Delete has no confirmation here, unlike the list (TDS-01.E18).

Check: 32 interactive nodes = 4 page + 28 shell.

Detail: the default capture lists 32 interactive nodes: 4 page nodes (E01–E04, all matched) and 28
shell nodes (SHELL-01).
