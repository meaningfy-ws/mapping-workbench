# SHC-07 Edit SHACL shape file (file resource)

| | |
|---|---|
| Route | `/app/shacl-test-suites/[id]/resource-manager/[fid]/edit` |
| Reached from | SHC-05.E07, SHC-05.E09b; SHC-01.E17 |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/shacl-test-suites/[id]/resource-manager/[fid]/edit.js:47@6cb1672c`; form `mapping_workbench/frontend/src/sections/app/file-manager/file-resource-edit-form.js:27@6cb1672c` |
| Images | `img/SHC-07.png` (`ePO_core_shapes.ttl`, viewport), `img/SHC-07-zz.png`, `img/SHC-07-updated.png` |
| Capture | [`captures/SHC-07.json`](../../captures/SHC-07.json), `-zz`, `-updated` |

![SHC-07](../../img/SHC-07.png)

## Purpose

Read and change one shape file: metadata and Turtle content.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| SHC-07.E01 | Header | link | ← SHACL Test File Resources | navigate | — | SHC-05 |
| SHC-07.E02 | Form | text field | Title * | required, max 255 | — | — |
| SHC-07.E03 | Form | text area | Description | max 2048 | — | — |
| SHC-07.E04 | Form | text area | Path | one segment per line | — | — |
| SHC-07.E05 | Form | text field | Filename | free text | — | — |
| SHC-07.E06 | Form | select | Format * | `SHACL.TTL` | — | — |
| SHC-07.E07 | Form | code editor | Content | the stored `content` (what validation uses) | — | — |
| SHC-07.E08 | Form | file button | Upload File | sends a file with the form | — | — |
| SHC-07.E09 | Actions | submit | Update | saves, toast, full page reload | `PATCH /shacl_test_suites/file_resources/{fid}` | SHC-07 |
| SHC-07.E10 | Actions | link button | Cancel | navigates to the suite list | — | SHC-01 |

Check: 39 interactive nodes = 11 page + 28 shell.

Detail (phase 3): 39 interactive nodes: 11 page nodes, all matched; 28 shell nodes. The default image
is viewport-only: the 343 kB `ePO_core_shapes.ttl` makes the full page very long.

## States

| State | Image | Notes |
|---|---|---|
| default | `img/SHC-07.png` | `ePO_core_shapes.ttl`, path `epo`, format SHACL.TTL; the whole file is loaded into the editor |
| zz | `img/SHC-07-zz.png` | the ZZ shape |
| updated | `img/SHC-07-updated.png` | after Update of the ZZ description: `PATCH` 200, page reloaded |

## Observations

- The whole shape file is fetched and put in the editor; there is no outline of the shapes it holds.
