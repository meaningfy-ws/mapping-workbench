# SHC-04 View SHACL test suite

| | |
|---|---|
| Route | `/app/shacl-test-suites/[id]/view` |
| Reached from | no link in the UI; by URL only (as SPQ-04) |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/shacl-test-suites/[id]/view.js:27@6cb1672c`; details `mapping_workbench/frontend/src/sections/app/file-manager/file-collection-basic-details.js:19@6cb1672c` |
| Images | `img/SHC-04.png` |
| Capture | [`captures/SHC-04.json`](../../captures/SHC-04.json) |

![SHC-04](../../img/SHC-04.png)

## Purpose

Read-only title and description of a SHACL suite, with Edit and Delete. Identical to SPQ-04.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| SHC-04.E01 | Header | link | ← SHACL Test Suites | navigate | — | SHC-01 |
| SHC-04.E02 | Tabs | tab | Details | only tab | — | — |
| SHC-04.E03 | Actions | button | Edit | navigate | — | SHC-03 |
| SHC-04.E04 | Actions | button | Delete | deletes suite, shapes and package links, **no confirmation** | `DELETE /shacl_test_suites/{id}` | SHC-01 |

Not acted on: E04 on `epo` (the behaviour is captured on SPQ-04/deleted).

Check: 32 interactive nodes = 4 page + 28 shell.

Detail (phase 3): 32 interactive nodes: 4 page nodes, all matched; 28 shell nodes.

## States

| State | Image | Notes |
|---|---|---|
| default | `img/SHC-04.png` | `epo`, empty description |
