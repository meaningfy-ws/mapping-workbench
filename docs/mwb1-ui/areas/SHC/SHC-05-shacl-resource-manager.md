# SHC-05 SHACL suite resource manager (shape file list)

| | |
|---|---|
| Route | `/app/shacl-test-suites/[id]/resource-manager` (`?fid=` after a create, ignored) |
| Reached from | SHC-01.E14 (Assets); SHC-03.E05 (Resources); back links of SHC-06, SHC-07; after SHC-06 Create |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/shacl-test-suites/[id]/resource-manager/index.js:85@6cb1672c`; shared components as listed in [SPQ-05](../SPQ/SPQ-05-sparql-resource-manager.md#the-shared-resource-manager-pattern) |
| Images | `img/SHC-05.png` (`epo`), `-zz`, `-menu`, `-upload`, `-empty` |
| Capture | [`captures/SHC-05.json`](../../captures/SHC-05.json) and one per state |

![SHC-05](../../img/SHC-05.png)

## Purpose

Browse the shape files of one SHACL suite, add or upload shape files, open one for editing, delete
one. Same page and components as SPQ-05 (the shared resource-manager pattern is described there).

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| SHC-05.E01 | Header | link | App | navigate | — | HOME-01 |
| SHC-05.E02 | Header | link | SHACL Test Suites | navigate | — | SHC-01 |
| SHC-05.E03 | Header | button | Upload | "Upload Files" dialog: Format `SHACL.TTL` only, no Type, dropzone (any file type, "Max file size is 3 MB") | `POST /shacl_test_suites/{id}/file_resources` per file | SHC-05/upload |
| SHC-05.E04 | Header | link button | Add | navigate | — | SHC-06 |
| SHC-05.E05 | View bar | toggle | grid | card view | — | — |
| SHC-05.E06 | View bar | toggle | list | row view | — | — |
| SHC-05.E07 | Item | clickable title / icon | <file title> | navigate | — | SHC-07 |
| SHC-05.E08 | Item | icon button | ⋮ | item menu | — | SHC-05/menu |
| SHC-05.E09a | Item menu | item | Copy Link | does nothing (closes) | — | — |
| SHC-05.E09b | Item menu | item | Edit | navigate | — | SHC-07 |
| SHC-05.E09c | Item menu | item | Delete | deletes the file, **no confirmation**, reloads list | `DELETE /shacl_test_suites/file_resources/{fid}` | SHC-05 |
| SHC-05.E10 | Pagination | select | rows per page | page size | `GET …/file_resources?page=&limit=` | — |
| SHC-05.E11 | Pagination | buttons | first / previous / 1 / next / last | paging | same | — |

Check: 41 interactive nodes = 13 page + 28 shell.

Detail (phase 3): 41 interactive nodes: 13 page nodes (E01–E06, one ⋮, E10, E11 ×5), all matched;
28 shell nodes.

## States

| State | Image | Notes |
|---|---|---|
| default | `img/SHC-05.png` | `epo`: one card `ePO_core_shapes.ttl`, `SHACL.TTL`, raw "Created at" timestamp |
| zz | `img/SHC-05-zz.png` | ZZ suite with "ZZ capture shape" |
| menu | `img/SHC-05-menu.png` | Copy Link / Edit / Delete |
| upload | `img/SHC-05-upload.png` | Format SHACL.TTL, dropzone; no Type select (SHACL files have no type) |
| empty | `img/SHC-05-empty.png` | after deleting the ZZ shape: `DELETE` 200, empty list |

## Observations

- Same gaps as SPQ-05: no search/sort despite the `ItemSearch` name, dead "Copy Link", unconfirmed
  delete, raw UTC timestamps, unused details drawer.
