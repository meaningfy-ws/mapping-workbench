# TDS-01 Test data suites: list

| | |
|---|---|
| Route | `/app/test-data-suites` (after create: `?id=<new suite id>`, ignored by the page) |
| Reached from | sidebar "Source & Target" and stepper "Source & Target" (SHELL-01; `layouts/app/config.js:39`); tab "Source Files" of the Source & Target tabs (ONT pages); back links TDS-02.E01, TDS-03.E01, TDS-04.E01, TDS-08.E01; breadcrumb TDS-05.E04, TDS-09.E02; Cancel on TDS-02/03/06/07; after create TDS-02.E07; after delete TDS-04.E04 |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/test-data-suites/index.js:54@6cb1672c`; table `mapping_workbench/frontend/src/sections/app/file-manager/test-data-collection-list-table.js:273@6cb1672c`; import dialog `mapping_workbench/frontend/src/sections/app/file-manager/file-collection-uploader.js:19@6cb1672c`; bulk assign `mapping_workbench/frontend/src/sections/app/mapping-package/components/mapping-packages-bulk-assigner.js:16@6cb1672c` |
| Images | `img/TDS-01.png`, `-expanded`, `-row-menu`, `-row-upload`, `-delete-confirm`, `-import`, `-to-packages`, `-search`, `-sorted` |
| Capture | [`captures/TDS-01.json`](../../captures/TDS-01.json) (and one JSON per state) |

![TDS-01](../../img/TDS-01.png)

## Purpose

List the project's test data suites (collections of sample XML notices), find one, open its files,
import suites from a ZIP, create a suite, and assign suites to mapping packages.

## Regions

1. **Source & Target tabs**: Source Files (this page), Ontology Files, Ontology Terms, Namespaces.
2. **Toolbar**: search box (left); "Import Test Data Suites" and "Create Test Data Suite" (right).
3. **Table card**: bulk action "To Packages"; columns select / expand, Title, Packages (chips of the
   mapping packages that include the suite), Created, row menu "…".
4. **Expanded row** (one at a time): description (if any) and every file of the suite with Edit and
   Delete.
5. **Pagination**: rows per page (5, 10, 25, 50, All), first/previous/page/next/last.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| TDS-01.E01 | tabs | tab | Source Files | current tab | — | TDS-01 |
| TDS-01.E02 | tabs | tab | Ontology Files | navigate | — | `/app/ontology-files` (ONT) |
| TDS-01.E03 | tabs | tab | Ontology Terms | navigate | — | `/app/ontology-terms` (ONT) |
| TDS-01.E04 | tabs | tab | Namespaces | navigate | — | `/app/ontology-namespaces` (ONT) |
| TDS-01.E05 | toolbar | icon button + text input | Search | client-side filter on title (and a non-existent `package` field), on Enter or icon; clear "×" appears when active (`index.js:76`) | — (filters the loaded list) | — |
| TDS-01.E06 | toolbar | button | Import Test Data Suites | opens the import dialog (state `import`) | — | dialog |
| TDS-01.E07 | toolbar | link button | Create Test Data Suite | navigate | — | TDS-02 |
| TDS-01.E08 | table | button | To Packages | disabled until a row is selected; opens the "Mapping Packages" dialog (state `to-packages`) | — | dialog |
| TDS-01.E09 | table header | checkbox | (select all) | select / clear all rows of the page | — | — |
| TDS-01.E10 | table header | sort header | Title | client-side sort asc/desc | — | — |
| TDS-01.E11 | table header | sort header | Created | client-side sort asc/desc | — | — |
| TDS-01.E12 | row | checkbox | (select row) | adds the suite to the bulk selection | — | — |
| TDS-01.E13 | row | icon button `#expand_button` | (chevron) | expands the row: description and file list (state `expanded`) | files were already fetched on load, one call per row | — |
| TDS-01.E14 | row | icon button "Actions" | … | opens the row menu (state `row-menu`) | — | menu |
| TDS-01.E15 | row menu | menu item | Import test data | opens "Upload Files" for this suite (state `row-upload`): Format (XML, JSON), dropzone limited to the chosen MIME type, "Max file size is 3 MB" | on upload `POST /test_data_suites/{id}/file_resources` per file | dialog |
| TDS-01.E16 | row menu | menu item | View | navigate | — | TDS-04 |
| TDS-01.E17 | row menu | menu item | Edit | navigate | — | TDS-03 |
| TDS-01.E18 | row menu | menu item | Delete | confirm "Delete It?" (state `delete-confirm`), Yes deletes the suite and reloads the list | `DELETE /test_data_suites/{id}` | TDS-01 |
| TDS-01.E19 | expanded row | button | Edit (per file) | navigate | — | TDS-07 |
| TDS-01.E20 | expanded row | button | Delete (per file) | confirm "Delete It?", Yes deletes the file | `DELETE /test_data_suites/file_resources/{fid}` | — |
| TDS-01.E21 | pagination | select | rows per page | 5, 10, 25 (default), 50, All | — | — |
| TDS-01.E22 | pagination | buttons | first / previous / page n / next / last | client-side paging | — | — |

Dialogs:

| id | dialog | kind | label | does | API call |
|---|---|---|---|---|---|
| TDS-01.E23 | import | dropzone | Click to upload or drag and drop ("ZIP archive with Test Data Suites") | accepts `.zip`; Upload imports each archive in turn with a toast per file, then closes; the list is **not** refreshed (`file-collection-uploader.js:47`) | `POST /test_data_suites/tasks/import` (multipart) — not run |
| TDS-01.E24 | import | icon button | × | close | — |
| TDS-01.E25 | to-packages | checkbox list | All Packages / one per package | choose packages | — |
| TDS-01.E26 | to-packages | button | Assign | assigns the selected suites to the checked packages, then reloads the list | `POST /test_data_suites/assign_mapping_packages` — not run |
| TDS-01.E27 | row-upload | select / dropzone / × | Format, dropzone, close | as TDS-05 upload dialog (shared `FileUploader`), with `onlyAcceptedFormats` | see E15 |
| TDS-01.E28 | delete-confirm | buttons | No / Yes | cancel / confirm | see E18, E20 |

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/TDS-01.png` | 6 suites, all in the one package; "Showing 1-6 of 6 items" |
| expanded | `img/TDS-01-expanded.png` | `sampling_eforms_all_can-1.13` open: all 39 files listed (the row fetch uses `limit` = all), each with Edit / Delete |
| row-menu | `img/TDS-01-row-menu.png` | Import test data, View, Edit, Delete |
| row-upload | `img/TDS-01-row-upload.png` | "Upload Files", Format = XML |
| delete-confirm | `img/TDS-01-delete-confirm.png` | "Delete It? Are you sure you want to delete it?" No / Yes (cancelled) |
| import | `img/TDS-01-import.png` | "Import Test Data Suites" ZIP dropzone (not run) |
| to-packages | `img/TDS-01-to-packages.png` | one suite selected; dialog shows the package **unchecked** although the suite is already in it (not assigned) |
| search | `img/TDS-01-search.png` | "cn" → 2 suites |
| sorted | `img/TDS-01-sorted.png` | sorted by title |
| empty | `img/TDS-01-empty.png` | empty project "ZZ capture empty project" (non-admin user `zz-capture`): tabs, search, Import, Create, "To Packages" bulk bar, header row and pagination; no rows and no empty-state message or call to action. `GET /test_data_suites?project=…&page=0` 200. 46 interactive nodes (`captures/TDS-01-empty.json`). |
| no-project | `img/TDS-01-no-project.png` | user with no session project: the page requests `GET /test_data_suites?page=0` without `project` (200, **every project's suites**, then their file resources) and `GET /mapping_packages?page=0` (424), and is sent to `/424` (SHELL-06); the image is the splash during that redirect. |

API calls on load: `GET /test_data_suites?project=…&page=0`, `GET /mapping_packages?project=…&page=0`,
then one `GET /test_data_suites/{id}/file_resources?page=0` per suite (6 calls), all 200.

## Observations

- Each row fetches all its files when the list loads, even if never expanded (N+1 calls;
  `test-data-collection-list-table.js:63`).
- The row menu has no entry to the resource manager (TDS-05): it is reached only through Edit →
  "Resources" (TDS-03.E05). The VMR list (VMR-01) has an "Assets" entry instead; the two lists are
  different components (`test-data-collection-list-table.js` vs `file-collection-list-table.js`).
- "To Packages" dialog: its checkbox state is initialised with the selected **suite ids**, not the
  packages the suites are in, so it always opens unchecked (`mapping-packages-bulk-assigner.js:28`).
  What Assign does with an empty choice (remove from all packages?) was not tried.
- Import closes the dialog without refreshing the list (`file-collection-uploader.js:47`, the reload
  is commented out).
- The first header cell has `backgroundColor: 'red'` in code (`test-data-collection-list-table.js:362`);
  not visible in the dark theme.
- Search covers `title` and `package`, but suites have no `package` field (`index.js:57`).

Check: 65 interactive nodes = 37 page + 28 shell.

Detail: the default capture lists 65 interactive nodes: 37 page nodes (4 tabs, search icon + input,
Import, Create, To Packages, select-all, 2 sort headers, table scroll region, 6 × (checkbox, chevron,
actions), 6 pagination controls — all matched to E01–E22) and 28 shell nodes (SHELL-01).
