# TDS-08 View test data file (shows the suite)

| | |
|---|---|
| Route | `/app/test-data-suites/[id]/resource-manager/[fid]/view` |
| Reached from | nothing links here (no use of `resource_manager.view` in the code); URL only |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/test-data-suites/[id]/resource-manager/[fid]/view.js:27@6cb1672c`; details `mapping_workbench/frontend/src/sections/app/file-manager/file-collection-basic-details.js:19@6cb1672c` |
| Images | `img/TDS-08.png`, `img/TDS-08-delete-deletes-suite.png` |
| Capture | [`captures/TDS-08.json`](../../captures/TDS-08.json) |

![TDS-08](../../img/TDS-08.png)

## Purpose

Meant to show one file. As built, it loads the **suite** (`useItem(sectionApi, id)` with the suite
API, `view.js:37`; `fid` is never read) and renders a copy of TDS-04.

## Regions

Back link "Test Data Suites"; suite title and id chip; tab "Details"; card "Basic Details" (suite
title and description); Edit, Delete.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| TDS-08.E01 | top | link | ← Test Data Suites | navigate | — | TDS-01 |
| TDS-08.E02 | tabs | tab | Details | the only tab | — | — |
| TDS-08.E03 | actions | button | Edit | edits the **suite** | — | TDS-03 |
| TDS-08.E04 | actions | button | Delete | deletes the **whole suite**, without confirmation | `DELETE /test_data_suites/{id}` | TDS-01 |

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/TDS-08.png` | route for file `178056-2025.xml`, page shows suite `sampling_eforms_all_can-1.13`; only `GET /test_data_suites/{id}` is called |
| delete-deletes-suite | `img/TDS-08-delete-deletes-suite.png` | on the ZZ suite's file URL, Delete → `DELETE /test_data_suites/6b14176beb687b428af7e2ff` 200 and back on TDS-01: the suite, not the file, is gone |

## Observations

- Dead and dangerous: unreachable from the UI, shows the wrong record, and its Delete removes the
  parent suite with all its files. The VMR copy (VMR-08) is the same.

Check: 32 interactive nodes = 4 page + 28 shell.

Detail: the default capture lists 32 interactive nodes: 4 page nodes (E01–E04, all matched) and 28
shell nodes (SHELL-01).
