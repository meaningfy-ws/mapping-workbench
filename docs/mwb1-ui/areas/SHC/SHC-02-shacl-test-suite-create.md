# SHC-02 Create SHACL test suite

| | |
|---|---|
| Route | `/app/shacl-test-suites/create` |
| Reached from | SHC-01.E05 |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/shacl-test-suites/create.js:17@6cb1672c`; form `mapping_workbench/frontend/src/sections/app/file-manager/file-collection-edit-form.js:28@6cb1672c` |
| Images | `img/SHC-02.png`, `img/SHC-02-empty-submit.png`, `img/SHC-02-created.png` |
| Capture | [`captures/SHC-02.json`](../../captures/SHC-02.json) and one per state |

![SHC-02](../../img/SHC-02.png)

## Purpose

Create an empty SHACL suite and optionally link it to mapping packages. Same form as SPQ-02 without
the Type field.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| SHC-02.E01 | Header | link | ← SHACL Test Suites | navigate | — | SHC-01 |
| SHC-02.E02 | Form | text field | Title * | required, max 255 (browser bubble first) | — | — |
| SHC-02.E03 | Form | text area | Description | max 2048 | — | — |
| SHC-02.E04 | Form | checkbox | All Packages | all / none | — | — |
| SHC-02.E05 | Form | checkbox (per package) | Package eForms all subtypes, SDK v1.13, ePO 4.0.0 | `refers_to_mapping_package_ids`; backend appends the new suite to each (`backend/shacl_test_suite/services/api.py:37`) | — | — |
| SHC-02.E06 | Actions | submit | Create | creates; toast "SHACL Test Suite created" | `POST /shacl_test_suites` | SHC-01 |
| SHC-02.E07 | Actions | link button | Cancel | navigate | — | SHC-01 |

Check: 37 interactive nodes = 9 page + 28 shell.

Detail (phase 3): 37 interactive nodes: 9 page nodes (E01–E07 plus the two `<li>` wrappers of E04/E05),
all matched; 28 shell nodes.

## States

| State | Image | Notes |
|---|---|---|
| default | `img/SHC-02.png` | empty form |
| empty-submit | `img/SHC-02-empty-submit.png` | browser bubble on Title |
| created | `img/SHC-02-created.png` | "ZZ capture SHACL suite": `POST` 201, list with toast |
