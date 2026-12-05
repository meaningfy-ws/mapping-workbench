# SHC-08 View SHACL shape file (file resource) — shows the suite

| | |
|---|---|
| Route | `/app/shacl-test-suites/[id]/resource-manager/[fid]/view` |
| Reached from | no link in the UI; by URL only |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/shacl-test-suites/[id]/resource-manager/[fid]/view.js:27@6cb1672c` |
| Images | `img/SHC-08.png` |
| Capture | [`captures/SHC-08.json`](../../captures/SHC-08.json) |

![SHC-08](../../img/SHC-08.png)

## Purpose

Meant as a read-only view of one shape file. As built (same defect as SPQ-08) it loads the suite
(`shaclTestSuitesApi`, `view.js:13`) by `id`, ignores `fid`, and shows the suite `epo`.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| SHC-08.E01 | Header | link | ← SHACL Test Suites | navigate | — | SHC-01 |
| SHC-08.E02 | Tabs | tab | Details | only tab | — | — |
| SHC-08.E03 | Actions | button | Edit | opens the suite editor | — | SHC-03 |
| SHC-08.E04 | Actions | button | Delete | deletes the **whole suite**, no confirmation | `DELETE /shacl_test_suites/{id}` | SHC-01 |

Not acted on: E04.

Check: 32 interactive nodes = 4 page + 28 shell.

Detail (phase 3): 32 interactive nodes: 4 page nodes, all matched; 28 shell nodes.

## States

| State | Image | Notes |
|---|---|---|
| default | `img/SHC-08.png` | suite `epo` shown for file `ePO_core_shapes.ttl`; only `GET /shacl_test_suites/{id}` is called |
