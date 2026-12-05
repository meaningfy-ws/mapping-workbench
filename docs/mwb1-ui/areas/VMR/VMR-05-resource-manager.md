# VMR-05 Value mapping resource collection: resource manager

| | |
|---|---|
| Route | `/app/value-mapping-resources/[id]/resource-manager` (after a file create: `?fid=<new>`, ignored) |
| Reached from | VMR-01.E12 "Assets"; VMR-03.E05 "Resources"; back links VMR-06.E01, VMR-07.E01; after file create VMR-06.E09 |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/value-mapping-resources/[id]/resource-manager/index.js:85@6cb1672c`; shared `mapping_workbench/frontend/src/sections/app/file-manager/` `item-search.js:27`, `item-list.js:14`, `item-list-card.js:19`, `item-list-row.js:18`, `item-menu.js:9`, `file-uploader.js:20` |
| Images | `img/VMR-05.png`, `-list`, `-upload`, `-item-menu`, `-empty`, `-default-collection`, `-page-3` |
| Capture | [`captures/VMR-05.json`](../../captures/VMR-05.json) |

![VMR-05](../../img/VMR-05.png)

## Purpose

See, upload, add and open the CSV/JSON files of one value-mapping collection.

## Shared component (cross-reference)

Same resource manager pattern as TDS-05 and the SPARQL/SHACL suite managers (see TDS-05 "Shared
component"). This copy uses `file-manager/item-search.js` (grid/list toggle only — **no search
box**) and keeps its own paging state that refetches from the server on every page or size change
(`index.js:104`). It also mounts an `ItemDrawer` whose dialog is never opened (`index.js:219`).

## Regions

Header "Resource Manager: <title>" with breadcrumb App • Value Mapping Resources • Resource Manager;
Upload, Add; toggle bar; card grid or rows; pagination.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| VMR-05.E01 | header | button | Upload | "Upload Files" (state `upload`): Format CSV / JSON (default JSON), dropzone (any type, 3 MB note), × | `POST /resource_collections/{id}/file_resources` per file (multipart: title = file name, format, file, content, project) | VMR-05 refreshed |
| VMR-05.E02 | header | link button | Add | navigate | — | VMR-06 |
| VMR-05.E03 | breadcrumb | link | App | navigate | — | HOME-01 |
| VMR-05.E04 | breadcrumb | link | Value Mapping Resources | navigate | — | VMR-01 |
| VMR-05.E05 | toolbar | toggle | grid / list | card or row view (state `list`) | — | — |
| VMR-05.E06 | card / row | clickable title and icon | file title | navigate | — | VMR-07 |
| VMR-05.E07 | card / row | icon button | ⋮ | file menu (state `item-menu`) | — | menu |
| VMR-05.E08 | file menu | menu item | Copy Link | only closes the menu | — | — |
| VMR-05.E09 | file menu | menu item | Edit | navigate | — | VMR-07 |
| VMR-05.E10 | file menu | menu item | Delete | deletes the file without confirmation | `DELETE /resource_collections/file_resources/{fid}` | VMR-05 |
| VMR-05.E11 | pagination | select + buttons | rows per page; first / prev / pages / next / last | refetches | `GET /resource_collections/{id}/file_resources?page=n&limit=m` | — |

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/VMR-05.png` | ZZ collection with three files: `ZZ capture values.json` (made on VMR-06), and two copies of the CSV — one uploaded without the dialog's `content` field (empty content), one uploaded as the dialog does (content read from the file) |
| list | `img/VMR-05-list.png` | row view |
| upload | `img/VMR-05-upload.png` | "Upload Files", Format JSON |
| item-menu | `img/VMR-05-item-menu.png` | Copy Link, Edit, Delete |
| empty | `img/VMR-05-empty.png` | a fresh ZZ collection: no cards, "Showing 0" |
| default-collection | `img/VMR-05-default-collection.png` | "Default": 25 of 56 JSON files, pages 1–3 |
| page-3 | `img/VMR-05-page-3.png` | page 3 of "Default": `GET …file_resources?page=2&limit=25` |

## Observations

- Paging works here (server side), unlike TDS-05 where files after the 25th are lost.
- No search, although the TDS copy has one; nothing to sort by either (the sort handler exists but
  no control is shown).
- The upload dialog sends `content` = the string `undefined` (`file-uploader.js:57`); the server
  then reads the file because a `content` field is present (`backend/file_resource/models/file_resource.py:45`).
  A client that omits `content` gets an empty file (seen with the first ZZ upload).
- "Created at" shows raw UTC ISO time.

Check: 43 interactive nodes = 15 page + 28 shell.

Detail: the default capture (ZZ collection, 3 files) lists 43 interactive nodes: 15 page nodes
(Upload, Add, 2 breadcrumb links, 2 toggles, 3 card menus, 6 pagination controls — matched to
E01–E11; card titles are not in the snapshot) and 28 shell nodes (SHELL-01).
