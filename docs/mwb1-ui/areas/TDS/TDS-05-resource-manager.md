# TDS-05 Test data suite: assets (resource) manager

| | |
|---|---|
| Route | `/app/test-data-suites/[id]/resource-manager` (after a file create: `?fid=<new file>`, ignored) |
| Reached from | TDS-03.E05 "Resources"; back links TDS-06.E01, TDS-07.E01; after file create TDS-06.E11 |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/test-data-suites/[id]/resource-manager/index.js:27@6cb1672c`; shared components in `mapping_workbench/frontend/src/sections/app/file-manager/`: `item-list.js:14`, `item-list-card.js:19`, `item-list-row.js:18`, `item-menu.js:9`, `file-uploader.js:20`; search bar `mapping_workbench/frontend/src/sections/app/files-form/item-search.js:16@6cb1672c` |
| Images | `img/TDS-05.png`, `-list`, `-search`, `-upload`, `-item-menu`, `-empty`, `-file-deleted` |
| Capture | [`captures/TDS-05.json`](../../captures/TDS-05.json) |

![TDS-05](../../img/TDS-05.png)

## Purpose

See the XML files of one suite as cards or rows, upload or add files, and open a file to edit it.

## Shared component (cross-reference)

This is the **resource manager pattern** used by TDS, VMR (VMR-05) and the SPARQL and SHACL suites:
the page composes `ItemSearch` + `ItemList` (`ItemListCard` / `ItemListRow` + `ItemMenu`) +
`FileUploader` from `src/sections/app/file-manager/`. Differences: TDS uses the `ItemSearch` from
`src/sections/app/files-form/item-search.js` (with a search box) and client-side paging; VMR, SPARQL
and SHACL use `src/sections/app/file-manager/item-search.js` (view toggle only, no search box) and
server-side paging.

## Regions

1. **Header**: "Assets Manager: <suite title>", breadcrumb App • Test Data Suites • Assets Manager;
   Upload and Add (right).
2. **Search bar**: search input, grid/list toggle.
3. **File list**: grid of cards (title, ⋮ menu, file icon, `<identifier>.<format>`, "Created at <raw
   ISO time>") or rows (list view); pagination at the bottom.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| TDS-05.E01 | header | button | Upload | opens "Upload Files" (state `upload`) | — | dialog |
| TDS-05.E02 | header | link button | Add | navigate | — | TDS-06 |
| TDS-05.E03 | breadcrumb | link | App | navigate | — | HOME-01 |
| TDS-05.E04 | breadcrumb | link | Test Data Suites | navigate | — | TDS-01 |
| TDS-05.E05 | search | text input `itemName` | Search | on Enter filters the loaded files by title (client side) | — | — |
| TDS-05.E06 | search | toggle | grid | card view (default) | — | — |
| TDS-05.E07 | search | toggle | list | row view (state `list`) | — | — |
| TDS-05.E08 | card / row | text + icon (clickable, not a button) | file title, file icon | navigate to edit | — | TDS-07 |
| TDS-05.E09 | card / row | icon button | ⋮ | opens the file menu (state `item-menu`) | — | menu |
| TDS-05.E10 | file menu | menu item | Copy Link | **only closes the menu**, copies nothing (`item-menu.js:34`) | — | — |
| TDS-05.E11 | file menu | menu item `#edit_menu_item` | Edit | navigate | — | TDS-07 |
| TDS-05.E12 | file menu | menu item `#delete_menu_item` | Delete | deletes the file **without confirmation**, reloads the list (`item-list-card.js:31`) | `DELETE /test_data_suites/file_resources/{fid}` | TDS-05 |
| TDS-05.E13 | pagination | select | rows per page | 5, 10, 25, 50, All — client side only, no refetch | — | — |
| TDS-05.E14 | pagination | buttons | first / previous / page / next / last | client side only | — | — |
| TDS-05.E15 | upload dialog | select | Format * | XML (default) or JSON | — | — |
| TDS-05.E16 | upload dialog | dropzone | Click to upload or drag and drop (Max file size is 3 MB) | collects files (any type here; TDS-01.E15 restricts by format); Upload sends one request per file with title = file name | `POST /test_data_suites/{id}/file_resources` (multipart: title, format, file, content, project) | TDS-05 refreshed |
| TDS-05.E17 | upload dialog | icon button | × | close | — | — |

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/TDS-05.png` | `sampling_eforms_all_can-1.13`: 25 cards, "Showing 1-25 of 25 items" — the suite has **39** files (FIND below) |
| list | `img/TDS-05-list.png` | row view |
| search | `img/TDS-05-search.png` | "2034" → matching cards only |
| upload | `img/TDS-05-upload.png` | "Upload Files", Format XML, dropzone (not used: the capture tool cannot attach files) |
| item-menu | `img/TDS-05-item-menu.png` | Copy Link, Edit, Delete |
| empty | `img/TDS-05-empty.png` | ZZ suite with no files: header, search bar, empty card, "Showing 0" |
| file-deleted | `img/TDS-05-file-deleted.png` | ZZ suite after ⋮ → Delete on its one file: `DELETE` 200, no confirmation, list empty again |

On load: `GET /test_data_suites/{id}/file_resources?page=0&limit=25`, `GET /test_data_suites/{id}`.

## Observations

- **Files beyond the first 25 are unreachable.** The page asks the server for page 0 with limit 25
  (`index.js:51`), then pages that subset again on the client (`ItemList count={itemsSearch.count}`,
  `index.js:134`); the effect only re-runs when `id` changes (`index.js:44`). For the 39-file suite
  the pager says "1-25 of 25"; 3 of the 6 imported suites (31, 39, 28 files) are cut. The same
  files are all visible in TDS-01's expanded row. VMR-05 does refetch per page (VMR-05 `page-3`).
- The search box (E05) works only on Enter and only within the 25 loaded files.
- "Created at" shows the raw UTC ISO string, not the user's time-zone setting used elsewhere
  (`item-list-card.js:118`).
- The page title says "Assets Manager", the code and the VMR copy say "Resource Manager"; the
  card's second line shows `<identifier>.XML`, not the file name.
- No link to the file view page (TDS-08) exists anywhere: cards and menus open the edit page.

Check: 66 interactive nodes = 38 page + 28 shell.

Detail: the default capture lists 66 interactive nodes: 38 page nodes (Upload, Add, 2 breadcrumb
links, search input, 2 view toggles, 25 card menu buttons, 6 pagination controls — matched to
E01–E14; card titles and icons are clickable `Typography`/`Box`, not in the snapshot) and 28 shell
nodes (SHELL-01).
