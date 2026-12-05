# SPQ-05 SPARQL suite resource manager (query list)

| | |
|---|---|
| Route | `/app/sparql-test-suites/[id]/resource-manager` (`id` = suite id; `?fid=` after a query create, ignored) |
| Reached from | SPQ-01.E14 (row menu "Assets"); SPQ-03.E06 "Resources"; back links of SPQ-06 and SPQ-07; after SPQ-06 Create |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/sparql-test-suites/[id]/resource-manager/index.js:87@6cb1672c`; shared components in `mapping_workbench/frontend/src/sections/app/file-manager/`: `item-search.js:27`, `item-list.js:14`, `item-list-card.js:19`, `item-list-row.js:18`, `item-menu.js:9`, `file-uploader.js:20` |
| Images | `img/SPQ-05.png` (`cm_assertions`, grid), `-zz`, `-list`, `-menu`, `-upload`, `-empty` |
| Capture | [`captures/SPQ-05.json`](../../captures/SPQ-05.json) and one per state |

![SPQ-05](../../img/SPQ-05.png)

## Purpose

Browse the queries ("file resources") of one suite, add one in the editor, upload query files, open a
query for editing, delete it.

## The shared resource-manager pattern

SPQ-05…08, SHC-05…08, the test data suite resource manager (TDS) and the value mapping resource
manager (VMR) are the same page assembled from the same components; only the API objects differ
(`sparqlTestSuitesApi` + `sparqlTestFileResourcesApi` here). Shared sources:
`sections/app/file-manager/` — `file-collection-list-table.js` (suite list), `file-collection-edit-form.js`
(suite form), `file-collection-basic-details.js` (suite view), `item-search.js` / `item-list.js` /
`item-list-card.js` / `item-list-row.js` / `item-menu.js` (this list), `file-uploader.js` (upload
dialog), `file-resource-edit-form.js` (query form). The list pages are copy-pasted per area
(`pages/app/<area>/[id]/resource-manager/index.js`), the SPARQL and SHACL ones differ only in
imports and indentation.

## Regions

1. **Header**: "Resource Manager: <suite title>", breadcrumbs App • SPARQL Test Suites • Resource
   Manager; Upload and Add buttons.
2. **View bar** (`ItemSearch`): grid / list toggle only — despite its name it has no search field and
   no sort control (`item-search.js:62`).
3. **Item list**: cards (3 per row) or rows; each shows the query title, `identifier.format`
   (here only the format, `RQ`), "Created at <raw ISO timestamp>" and a "⋮" menu.
4. **Pagination** (server-side, `page` + `limit`).

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| SPQ-05.E01 | Header | link | App (breadcrumb) | navigate | — | HOME-01 |
| SPQ-05.E02 | Header | link | SPARQL Test Suites (breadcrumb) | navigate | — | SPQ-01 |
| SPQ-05.E03 | Header | button | Upload | opens "Upload Files" dialog (E10–E13) | — | SPQ-05/upload |
| SPQ-05.E04 | Header | link button | Add | navigate | — | SPQ-06 |
| SPQ-05.E05 | View bar | toggle | grid | card view (default) | — | — |
| SPQ-05.E06 | View bar | toggle | list | row view | — | SPQ-05/list |
| SPQ-05.E07 | Item (card/row) | clickable title and file icon | <query title> | navigate to the editor (not exposed as a link/button to assistive tech: plain text with `onClick`) | — | SPQ-07 |
| SPQ-05.E08 | Item | icon button | ⋮ | opens the item menu E09 | — | SPQ-05/menu |
| SPQ-05.E09a | Item menu | menu item | Copy Link | **does nothing but close the menu** (`item-menu.js:34`) | — | — |
| SPQ-05.E09b | Item menu | menu item | Edit | navigate | — | SPQ-07 |
| SPQ-05.E09c | Item menu | menu item | Delete | **deletes the query at once, no confirmation**, then reloads the list | `DELETE /sparql_test_suites/file_resources/{fid}` | SPQ-05 |
| SPQ-05.E10 | Upload dialog | select | Format * | `RQ` only | — | — |
| SPQ-05.E11 | Upload dialog | select | Type | CM Assertion / Integration Test (default) / Other | — | — |
| SPQ-05.E12 | Upload dialog | dropzone + Upload | Click to upload or drag and drop ("Max file size is 3 MB") | one request per file, in parallel; title = file name; closes when the last one returns | `POST /sparql_test_suites/{id}/file_resources` (multipart: title, format, type, file, project) | SPQ-05 |
| SPQ-05.E13 | Upload dialog | icon button | × | closes (disabled while uploading) | — | — |
| SPQ-05.E14 | Pagination | select | rows per page (25) | page size, refetches | `GET …/file_resources?page=&limit=` | — |
| SPQ-05.E15 | Pagination | buttons | first / previous / 1…5 … 37 / next / last | page through 917 queries (37 pages) | same | — |

Check: 70 interactive nodes = 42 page + 28 shell.

Detail (phase 3): 70 interactive nodes: 42 page nodes — E01–E06 (6), 25 card "⋮" buttons (E08),
E14 (1), E15 (10) — all matched; 28 shell nodes. The card titles and icons (E07) are not in the
capture: they are `<p>`/`<div>` with click handlers.

## States

| State | Image | Notes |
|---|---|---|
| default | `img/SPQ-05.png` | `cm_assertions`, 25 of 917 cards; titles are file names `cm_assertion_<cm rule id>.rq` |
| zz | `img/SPQ-05-zz.png` | the ZZ suite with its one query |
| list | `img/SPQ-05-list.png` | row view: icon, title, format, "Created at …", ⋮ |
| menu | `img/SPQ-05-menu.png` | Copy Link / Edit / Delete |
| upload | `img/SPQ-05-upload.png` | Format RQ, Type Integration Test, dropzone; any file type accepted (`*/*`) |
| empty | `img/SPQ-05-empty.png` | after deleting the ZZ query from the menu: `DELETE` 200, empty grid, "Showing 0" pagination, no empty-state message |

API calls on load: `GET /sparql_test_suites/{id}/file_resources?page=0&limit=25`,
`GET /sparql_test_suites/{id}`.

## Observations

- The list shows the file name, the format and the creation time only: not the CM rule a query
  belongs to (`cm_rule.sdk_element_title`, e.g. BT-201-Contract-Language), not the type, not the
  query text. 917 cards named `cm_assertion_<id>.rq` cannot be told apart without opening each one.
- "Created at" prints the raw UTC ISO string (`2026-12-05T12:03:34.351000Z`), ignoring the time-zone
  setting that SPQ-01 honours (`item-list-card.js:118`, `item-list-row.js:115`).
- No search, filter or sort, although the page keeps `filters.query`, `sortBy` and `sortDir` state
  (`resource-manager/index.js:27`) and the backend has a text index on title, filename and content.
- A details drawer (`ItemDrawer`) is rendered but nothing opens it (`resource-manager/index.js:96`,
  `:222`): dead code.
- No link from here to the suite's edit or view page; the breadcrumb goes to the suite list.
- The upload sends `content: undefined` along with the file (`file-uploader.js:57`); the backend
  reads the file. Upload was not exercised (the capture tool cannot attach files).
