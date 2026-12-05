# SHC-03 Edit SHACL test suite

| | |
|---|---|
| Route | `/app/shacl-test-suites/[id]/edit` |
| Reached from | SHC-01.E15; SHC-04.E03; SHC-08.E03 |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/shacl-test-suites/[id]/edit.js:22@6cb1672c`; form `mapping_workbench/frontend/src/sections/app/file-manager/file-collection-edit-form.js:28@6cb1672c` |
| Images | `img/SHC-03.png` (`epo`), `img/SHC-03-updated.png` (ZZ) |
| Capture | [`captures/SHC-03.json`](../../captures/SHC-03.json), `-updated` |

![SHC-03](../../img/SHC-03.png)

## Purpose

Change a SHACL suite's title and description, or open its shape files.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| SHC-03.E01 | Header | link | ← SHACL Test Suites | navigate | — | SHC-01 |
| SHC-03.E02 | Form | text field | Title * | required, max 255 | — | — |
| SHC-03.E03 | Form | text area | Description | max 2048 | — | — |
| SHC-03.E04 | Actions | submit | Update | saves, toast, stays | `PATCH /shacl_test_suites/{id}` | SHC-03 |
| SHC-03.E05 | Actions | button | Resources | navigate | — | SHC-05 |
| SHC-03.E06 | Actions | link button | Cancel | navigate | — | SHC-01 |

Check: 34 interactive nodes = 6 page + 28 shell.

Detail (phase 3): 34 interactive nodes: 6 page nodes, all matched; 28 shell nodes.

## States

| State | Image | Notes |
|---|---|---|
| default | `img/SHC-03.png` | header `epo` + id chip, Title `epo`, empty description |
| updated | `img/SHC-03-updated.png` | ZZ suite after Update: `PATCH` 200, toast "SHACL Test Suite updated" |

## Observations

- Same React hook-order console warnings as SPQ-03 (early return before `useItem`).
