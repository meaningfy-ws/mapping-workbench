# TM-01 Triple map fragments: list

| | |
|---|---|
| Route | `/app/triple-map-fragments` (`?id=<fragment id>` after a create, ignored by the page) |
| Reached from | SHELL-01.E08 (stepper "Technical Mappings"), SHELL-01.E17 (side rail); HOME-01.E11 ("Implement"); tab "Mapping Rules" on the VMR list; back links and Cancel of TM-02 … TM-04; TM-02 after create |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/triple-map-fragments/index.js:26@6cb1672c`, table `mapping_workbench/frontend/src/sections/app/generic-triple-map-fragment/list-table.js:144@6cb1672c`, upload `mapping_workbench/frontend/src/sections/app/generic-triple-map-fragment/file-uploader.js:48@6cb1672c`, API `mapping_workbench/frontend/src/api/triple-map-fragments/generic.js:6@6cb1672c`; model `mapping_workbench/backend/triple_map_fragment/models/entity.py:75@6cb1672c` |
| Images | `img/TM-01.png`, `img/TM-01-expanded.png`, `img/TM-01-search.png`, `img/TM-01-row-menu.png`, `img/TM-01-delete-confirm.png`, `img/TM-01-upload.png`, `img/TM-01-packages-hover.png`, `img/TM-01-packages-dialog.png`, `img/TM-01-search-zz.png`, `img/TM-01-deleted.png` |
| Capture | [`captures/TM-01.json`](../../captures/TM-01.json) |

![TM-01](../../img/TM-01.png)

## Purpose

Manage the project's **generic triple map fragments**: the RML mapping files (Turtle or YAML) that
turn the XML notices into RDF. The user finds a fragment, reads its content, assigns it to mapping
packages, uploads files, or opens one to edit and test.

## What a triple map fragment is

A `GenericTripleMapFragment` (`entity.py:75`, collection `generic_triple_map_fragments`) holds one RML
file: `triple_map_uri` (in practice the file name, e.g. `Tender-can_v1.9+.rml.ttl`),
`triple_map_content`, `format` (TTL or YAML), `refers_to_mapping_package_ids` (the packages that use
it), and `latest_transformed_test_data` (the last test run, see TM-03). Local data: 86 fragments
from the imported package, all in package "Package eForms all subtypes, SDK v1.13, ePO 4.0.0".
("Generic" as opposed to *specific* fragments, which belong to one package and have no screen here.)

## Regions

1. Shell (SHELL-01).
2. Tabs Mapping Rules / Vocabulary Resources (the Technical Mappings stage).
3. Toolbar: search; Upload, Add.
4. Table: chevron, URI, Packages (chips; edit button on hover), Created, row actions.
5. Pagination.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| TM-01.E01 | tabs | tab | Mapping Rules | current tab | — | TM-01 |
| TM-01.E02 | tabs | tab | Vocabulary Resources | navigate | — | `/app/value-mapping-resources` (VMR) |
| TM-01.E03 | toolbar | icon button | (magnifier) | applies the search | — | — |
| TM-01.E04 | toolbar | text input | Search | applied on Enter or E03; matches `triple_map_uri` only (`index.js:29`), client side | — | `TM-01/search` |
| TM-01.E05 | toolbar | icon button | (×) | clears the search (visible when applied) | — | — |
| TM-01.E06 | toolbar | button | Upload | opens "Upload Files" | — | `TM-01/upload` |
| TM-01.E07 | upload dialog | select | Format * | TTL / YAML; sets the accepted extension (`.ttl` / `.yaml`) | — | — |
| TM-01.E08 | upload dialog | dropzone | Click to upload or drag and drop (max 3 MB) | adds files to the list; remove one / remove all | — | — |
| TM-01.E09 | upload dialog | button | Upload (shown once files are listed) | creates one fragment per file, URI = file name, content = file text, no package; then reloads the page (not run) | `POST /generic_triple_map_fragments` per file | TM-01 (reload) |
| TM-01.E10 | upload dialog | icon button | × | closes | — | — |
| TM-01.E11 | toolbar | link button | Add | navigate | — | TM-02 |
| TM-01.E12 | table | scroll region | (table) | horizontal scroll | — | — |
| TM-01.E13 | table header | sort | URI | sorts by `triple_map_uri` (client side) | — | — |
| TM-01.E14 | table header | sort | Created | sorts by `created_at` | — | — |
| TM-01.E15 | row | icon button | (chevron) | shows the content read only in a code viewer; only when the fragment has content | — | `TM-01/expanded` |
| TM-01.E16 | row, Packages cell | button (on hover) | (pencil) | opens "Mapping Rule Packages" | — | `TM-01/packages-dialog` |
| TM-01.E17 | packages dialog | checkboxes | All Packages / each package | choose the packages of this fragment | — | — |
| TM-01.E18 | packages dialog | button | Update | saves the package list; toast "Triple Map Fragment updated" (not run on real data) | `PATCH /generic_triple_map_fragments/{id}` | — |
| TM-01.E19 | row | icon button | Actions (…) | opens the row menu: Edit, Delete (no View, `generic.js:21`) | — | `TM-01/row-menu` |
| TM-01.E20 | row menu | menu item | Edit | navigate | — | TM-03 |
| TM-01.E21 | row menu | menu item | Delete | opens "Delete It?" | — | `TM-01/delete-confirm` |
| TM-01.E22 | confirm dialog | button | No | closes | — | — |
| TM-01.E23 | confirm dialog | button | Yes | deletes, then reloads the list | `DELETE /generic_triple_map_fragments/{id}` | TM-01 (reload) |
| TM-01.E24 | pagination | select | 25 (rows per page) | page size | — | — |
| TM-01.E25 | pagination | buttons | first / previous / 1–4 / next / last | page through (client side) | — | — |

Repeated per row: E15, E16, E19.

Load: shell calls, `GET /mapping_packages?project=…&page=0`, `GET /generic_triple_map_fragments?project=…&page=0` (all 86 in one response).

Check: 96 interactive nodes = 68 page + 28 shell.

Detail (phase 3): the capture lists 96 interactive nodes: 68 page nodes (2 tabs, search icon and input,
Upload, Add, the table region, 2 sort headers, 25 chevrons, 25 action buttons, rows per page, 8 page
buttons; matched to E01–E25) and 28 shell nodes (SHELL-01). E05, E16 and the dialogs appear in their
states.

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/TM-01.png` | 25 of 86 fragments, each with the one package chip |
| expanded | `img/TM-01-expanded.png` | `Tender-can_v1.9+.rml.ttl` content (prefixes, then `tedm:MG-…` triple maps); the column widths shift when a row opens |
| search | `img/TM-01-search.png` | "Lot" applied |
| row-menu | `img/TM-01-row-menu.png` | Edit / Delete |
| delete-confirm | `img/TM-01-delete-confirm.png` | "Delete It?" No / Yes (cancelled on real data) |
| upload | `img/TM-01-upload.png` | "Upload Files": Format TTL, dropzone (cancelled, no file chosen) |
| packages-hover | `img/TM-01-packages-hover.png` | the pencil button over the Packages cell |
| packages-dialog | `img/TM-01-packages-dialog.png` | "Mapping Rule Packages": All Packages, the package, Update (closed without saving) |
| search-zz | `img/TM-01-search-zz.png` | the `ZZ capture fragment` made in TM-02 |
| deleted | `img/TM-01-deleted.png` | after deleting the ZZ fragment: `DELETE … 200`, page reloaded, 86 fragments again (the pencil shows where the mouse rests); no success toast |
| empty / loading / error | not seen | |

## Observations

- No view action: the list never leads to TM-04 (finding, with TM-04).
- Upload ignores failures: each create's result is dropped (`file-uploader.js:67`, only `.finally`)
  and the page reloads when the last file finishes, so a rejected file disappears without a message
  (finding).
- The packages dialog has no Cancel (close by clicking outside); a failed Update only logs to the
  console (`list-table.js:79`).
- "Created" is the import time for every row (13:03:06); there is no "updated" column, no format
  column and no filter by package.
- The pencil appears only on hover, so the package assignment cannot be reached by keyboard.
