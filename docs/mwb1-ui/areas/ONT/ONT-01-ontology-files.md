# ONT-01 Ontology files

| | |
|---|---|
| Route | `/app/ontology-files` |
| Reached from | SHELL stepper "Source & Target" tabs (ONT-02.E02, ONT-06.E02, `/app/test-data-suites` tab "Ontology Files"); HOME-01.E02 "Add" and HOME-01.E03 "Upload" |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/ontology-files/index.js:34@6cb1672c`; list `sections/app/files-form/item-list.js:15@6cb1672c`, card `item-list-card.js:17@6cb1672c`, row `item-list-row.js:17@6cb1672c`, menu `sections/app/file-manager/item-menu.js:9@6cb1672c`, upload dialog `sections/app/files-form/file-uploader.js:19@6cb1672c`; API `src/api/ontology-files/index.js:5@6cb1672c`, `src/api/ontology-files/file-resources/index.js:5@6cb1672c`; backend `mapping_workbench/backend/ontology_suite/entrypoints/api/routes.py:23@6cb1672c` |
| Images | [`img/ONT-01.png`](../../img/ONT-01.png), `ONT-01-list.png`, `ONT-01-card-menu.png`, `ONT-01-view.png`, `ONT-01-upload.png`, `ONT-01-search.png`, `ONT-01-zz-uploaded.png`, `ONT-01-zz-view.png`, `ONT-01-zz-deleted.png` |
| Capture | [`captures/ONT-01.json`](../../captures/ONT-01.json) and one per state |

![ONT-01](../../img/ONT-01.png)

## Purpose

Hold the project's target ontology as Turtle files: add a file, read one, remove one. The files are
the input of terms discovery (ONT-02), which fills the terms and namespaces the rest of the
application checks CM rules against.

## Regions

1. **Shell** (SHELL-01).
2. **Source & Target tabs**: Source Files, Ontology Files (selected), Ontology Terms, Namespaces.
3. **Toolbar**: search field, grid/list toggle; "Add ontology file" on the right.
4. **File list**: one card (grid) or row (list) per file: file name, a document icon, a "⋮" menu.
   The six ePO 4.0.0 files: `eContract.ttl`, `eFulfilment.ttl`, `eNotice.ttl`, `eOrdering.ttl`,
   `ePO_core.ttl`, `eCatalogue.ttl`.
5. **Pagination** (client side, 25 per page).
6. **Dialogs**: file view (read-only Turtle editor), Upload Files.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| ONT-01.E01 | tabs | tab | Source Files | navigate | — | `/app/test-data-suites` (TDS-01) (`sections/app/source-and-target/index.js:7`) |
| ONT-01.E02 | tabs | tab | Ontology Files (selected) | — | — | ONT-01 |
| ONT-01.E03 | tabs | tab | Ontology Terms | navigate | — | ONT-02 |
| ONT-01.E04 | tabs | tab | Namespaces | navigate | — | ONT-06 |
| ONT-01.E05 | toolbar | button `#import_button` | Add ontology file | opens the Upload Files dialog | — | /upload (`index.js:100`) |
| ONT-01.E06 | toolbar | text input `itemName` | Search | on Enter, filters the loaded files client side by **file name or file content** (`index.js:40`, `item-search.js:22`) | — | — |
| ONT-01.E07 | toolbar | toggle | grid | card view (default) | — | — |
| ONT-01.E08 | toolbar | toggle | list | row view | — | /list |
| ONT-01.E09 | list | menu button (one per file) | ⋮ | opens the file menu | — | /card-menu (`item-list-card.js:62`, `item-list-row.js:104`) |
| ONT-01.E10 | list | click target (name, icon; per file; not a node in the capture) | file name | opens the file in the view dialog | `GET /ontology/ontology_files/{name}?project_id=` | /view (`index.js:69`) |
| ONT-01.E11 | file menu | menu item | Copy Link | closes the menu, copies nothing (FIND: dead) | — | — (`item-menu.js:34`) |
| ONT-01.E12 | file menu | menu item | Delete | deletes the file **at once, no confirmation**, then reloads the list | `DELETE /ontology/ontology_files/{name}?project_id=` | ONT-01 (`item-list-card.js:21`) |
| ONT-01.E13 | pagination | select | 25 (rows per page) | 5, 10, 25, 50, All (`api/section/index.js:15`) | — | — |
| ONT-01.E14 | pagination | buttons | first / previous / page n / next / last | page through the list | — | — |
| ONT-01.E15 | upload dialog | select (disabled) | Format * = TTL | the only format; disabled (`index.js:159`, `file-resources/index.js:7`) | — | — |
| ONT-01.E16 | upload dialog | dropzone | Click to upload or drag and drop (Max file size is 3 MB) | picks files; accepts `.ttl` (`text/ttl`) only (`file-resources/index.js:17`, `file-uploader.js:99`) | — | — |
| ONT-01.E17 | upload dialog | button (after files are picked) | Upload | reads each file as text and posts it; then reloads the list **and starts terms discovery** | `POST /ontology/ontology_files?project_id=` `{filename, content}`, then `POST /ontology/tasks/discover_terms` | ONT-01 (`file-uploader.js:45`, `index.js:64`) |
| ONT-01.E18 | upload dialog | buttons (after files are picked) | remove one / Remove all | clear picked files | — | — |
| ONT-01.E19 | upload dialog | icon button | × | closes the dialog | — | ONT-01 |
| ONT-01.E20 | view dialog | code viewer | (file content) | read-only Turtle, syntax highlighted, resizable; closes on backdrop click / Esc | — | — (`index.js:130`) |

Not present: a download action, a rename or edit action (the backend refuses updates:
`ontology_file_beanie_repository.py:65`), file metadata (the cards show neither format nor date: the
API returns only `filename` and `content`, `ontology_file_resource.py:46`).

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/ONT-01.png` | six cards in a 3-column grid; "Showing 1-6 of 6 items" |
| list | `img/ONT-01-list.png` | the same files as full-width rows |
| card-menu | `img/ONT-01-card-menu.png` | the ⋮ menu: Copy Link, Delete (red) |
| view | `img/ONT-01-view.png` | dialog titled `eContract.ttl` with the Turtle source, line numbers |
| upload | `img/ONT-01-upload.png` | "Upload Files": Format TTL (disabled), dropzone, "Max file size is 3 MB" |
| search | `img/ONT-01-search.png` | "fulfilment" → 2 files: `eFulfilment.ttl` and `ePO_core.ttl` (matched by content) |
| zz-uploaded | `img/ONT-01-zz-uploaded.png` | seventh card `ZZ capture.ttl` (created through the API, see Observations) |
| zz-view | `img/ONT-01-zz-view.png` | the ZZ file in the view dialog |
| zz-deleted | `img/ONT-01-zz-deleted.png` | after Delete on the ZZ card: back to six files; `DELETE …/ZZ%20capture.ttl` 200 |
| empty | — | not reachable without deleting real files; the list shows "No Data !" while loading (first capture) |

## What validation exists at upload (lead's FIND-028)

None on the Turtle itself:

- **UI**: the dropzone accepts only `.ttl` files (`file-resources/index.js:17`); the size caption
  "Max file size is 3 MB" is text only, no limit is passed to the dropzone (`file-uploader.js:166`).
- **Backend** (`POST /ontology/ontology_files`, `routes.py:86`): the body model checks the file name
  (4–256 chars, ends in a 3-letter extension, the extension is `ttl`) and that the content is not
  empty (`ontology_file_resource.py:29-43`); the repository rejects a duplicate name
  (`ontology_file_beanie_repository.py:50`). Nothing parses the content.
- The content is parsed only later, by terms discovery, which loads **all** files of the project into
  one rdflib graph (`ontology/services/terms.py:142-144`). One bad file makes the whole discovery
  fail, for every file, and the SHACL/SPARQL code that reads the files fails the same way.
- Errors are not shown: the frontend's create call catches every error and returns nothing
  (`file-resources/index.js:30-37`), and the dialog then closes and starts discovery as if the
  upload had worked (`file-uploader.js:57-63`). Checked: posting the same name twice returns
  `400 {"detail":"Ontology File ZZ capture.ttl already exists"}`; the UI would show nothing.

## Observations

- **Upload starts terms discovery** without asking (`index.js:64-67` → `handleDiscover`,
  `index.js:51`): every upload, even a failed one, queues a "Terms Discovery Task". For this reason
  the ZZ file was created through the API (same endpoint, `POST /ontology/ontology_files`), not
  through the dialog, so no discovery was started; viewing and deleting were done in the UI.
- Delete has no confirmation, and it does not remove the terms or namespaces discovered from the
  file: discovery only creates or updates terms (`terms.py:105-125`), never deletes them.
- "Copy Link" does nothing (`item-menu.js:34`: `onClick={onClose}`).
- Search looks into file content too, so short queries match everything ("core" matches all six
  files through `skos/core#`).
- The list call returns every file's full content (366 KB for the six ePO files) on each load
  (`routes.py:37`).
- The floating settings button sits on top of the "last page" pagination button at 1600 px
  (default image, bottom right; SHELL).

## Check

Check: 48 interactive nodes = 20 page + 28 shell.

Default capture: 48 interactive nodes = 20 page nodes (4 tabs E01–E04, add E05, search E06, 2
toggles E07–E08, 6 file menus E09, 6 pagination E13–E14), all matched, + 28 shell nodes (SHELL-01).
E10 (name/icon click targets) are `div`/`p` with click handlers, not counted by the capture; E11–E12
and E15–E20 appear only in their states.
