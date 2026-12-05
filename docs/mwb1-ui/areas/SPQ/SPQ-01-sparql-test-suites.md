# SPQ-01 SPARQL test suites (list)

| | |
|---|---|
| Route | `/app/sparql-test-suites` (optional `?id=<suite>` after a create; ignored) |
| Reached from | SHELL-01 sidebar "Quality Control" and stepper "Quality Control"; HOME-01.E13, HOME-01.E15; SHC-01.E01 (tab); back links of SPQ-02, SPQ-03, SPQ-04, SPQ-08; Cancel of SPQ-06, SPQ-07 |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/sparql-test-suites/index.js:52@6cb1672c`; table `mapping_workbench/frontend/src/sections/app/file-manager/file-collection-list-table.js:235@6cb1672c`; row actions `mapping_workbench/frontend/src/components/app/list/list-file-collection-actions.js:12@6cb1672c`; API `mapping_workbench/frontend/src/api/sparql-test-suites/index.js:4@6cb1672c` |
| Images | `img/SPQ-01.png` (default), `-expanded`, `-actions`, `-import`, `-search-empty`, `-select-all`, `-to-packages`, `-delete-confirm`, `-created` (list after SPQ-02 create, with toast) |
| Capture | [`captures/SPQ-01.json`](../../captures/SPQ-01.json) and one per state |

![SPQ-01](../../img/SPQ-01.png)

## Purpose

The list of the project's SPARQL test suites (collections of SPARQL queries used to validate the RDF
produced by a mapping package). From here the user creates, imports, edits, deletes suites, opens a
suite's queries (resource manager) and links suites to mapping packages. The project holds one suite,
`cm_assertions`, with 917 imported CM-assertion queries.

## Regions

1. **Quality Control tabs**: "SPARQL Suites" / "SHACL Suites" (`sections/app/quality-control/index.js:6`).
2. **Toolbar**: search box (left), "Import SPARQL Test Suites" and "Add" (right).
3. **Suite table** (shared `FileCollectionListTable`): bulk bar "To Packages", columns checkbox +
   expand chevron, Title, Packages (chips of the mapping packages that link the suite), Created, row
   "…" actions menu. An expanded row shows the description and one line per query with an "Edit"
   button.
4. **Pagination** (client-side: the whole list is fetched once, `use-items-search`).

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| SPQ-01.E01 | Tabs | tab | SPARQL Suites | current tab (router push to same route) | — | SPQ-01 |
| SPQ-01.E02 | Tabs | tab | SHACL Suites | router push | — | SHC-01 |
| SPQ-01.E03 | Toolbar | text input + submit icon | Search | client-side filter on `title` (`index.js:55`); applied on Enter or the search icon; clear "×" appears when a search is active | — | SPQ-01/search-empty when nothing matches |
| SPQ-01.E04 | Toolbar | button | Import SPARQL Test Suites | opens the import dialog (ZIP archive) | — (dialog) | SPQ-01/import |
| SPQ-01.E05 | Toolbar | link button | Add | navigate | — | SPQ-02 |
| SPQ-01.E06 | Table | button (disabled until a row is checked) | To Packages | opens the "Mapping Packages" assign dialog for the checked suites | — (dialog) | SPQ-01/to-packages |
| SPQ-01.E07 | Table header | checkbox | (select all) | checks every row on the page — including `cm_assertions`, whose own checkbox is disabled (FIND-074) | — | — |
| SPQ-01.E08 | Table header | sort label | Title | sorts the list by title (client-side) | — | — |
| SPQ-01.E09 | Table header | sort label | Created | sorts by `created_at` | — | — |
| SPQ-01.E10 | Row | checkbox | (row) | selects the suite for E06; **disabled for `cm_assertions`** (`index.js:64`, `selectable`) | — | — |
| SPQ-01.E11 | Row | icon button | chevron | expands/collapses the row: description + query list | none (the queries were already fetched on mount, see Observations) | SPQ-01/expanded |
| SPQ-01.E12 | Row | icon button | "…" (Actions) | opens the row menu E13–E16 | — | SPQ-01/actions |
| SPQ-01.E13 | Row menu | menu item | Upload | opens the "Upload Files" dialog for that suite (same dialog as SPQ-05.E02) | `POST /sparql_test_suites/{id}/file_resources` per file | stays |
| SPQ-01.E14 | Row menu | menu item | Assets | navigate (`list-file-collection-actions.js:17`) | — | SPQ-05 |
| SPQ-01.E15 | Row menu | menu item | Edit | navigate | — | SPQ-03 |
| SPQ-01.E16 | Row menu | menu item | Delete | opens "Delete It?" confirm; **Yes** deletes the suite, its queries and its package links, then reloads the page (`list-file-collection-actions.js:40`); **No** closes | `DELETE /sparql_test_suites/{id}` | SPQ-01/delete-confirm → SPQ-01 |
| SPQ-01.E17 | Expanded row | button (one per query) | Edit | navigate to the query editor | — | SPQ-07 |
| SPQ-01.E18 | Pagination | select | rows per page (25) | page size | — | — |
| SPQ-01.E19 | Pagination | buttons | first / previous / page n / next / last | page through the list | — | — |
| SPQ-01.E20 | Import dialog | dropzone + Upload | Click to upload / drag and drop (ZIP) | uploads each ZIP to the import task; toast per file; closes and reloads the list | `POST /sparql_test_suites/tasks/import` (multipart `file`, `project`) | SPQ-01 |
| SPQ-01.E21 | Import dialog | icon button | × | closes | — | SPQ-01 |
| SPQ-01.E22 | Assign dialog | checkbox list | All Packages / one per package | choose target packages | — | — |
| SPQ-01.E23 | Assign dialog | button | Assign | links the checked suites to the chosen packages; **replaces** each chosen package's whole SPARQL suite list (FIND-075); refreshes the table | `POST /sparql_test_suites/assign_mapping_packages` | SPQ-01 |

Not acted on (a ZIP import is a heavy action on shared data): E20 was captured up to the dialog;
E23 was captured up to the dialog and closed (Assign was not pressed); E16 was confirmed only on the
`ZZ capture` suite (that was deleted from SPQ-04, see there).

Check: 48 interactive nodes = 20 page + 28 shell.

Detail (phase 3): the default capture lists 48 interactive nodes: 20 page nodes (E01–E12, E18–E19 and
the table scroll container), all matched, and 28 shell nodes (SHELL-01). The expanded capture has
965 nodes: the 20 above plus one "Edit" (E17) per query, 917 in all.

## States

| State | Image | Notes |
|---|---|---|
| default | `img/SPQ-01.png` | one suite, `cm_assertions`, linked to "Package eForms all subtypes, SDK v1.13, ePO 4.0.0"; its row checkbox is disabled |
| expanded | `img/SPQ-01-expanded.png` | 917 query lines (title + Edit), one very long page; no paging inside the row |
| actions | `img/SPQ-01-actions.png` | row menu: Upload, Assets, Edit, Delete |
| import | `img/SPQ-01-import.png` | dialog "Import SPARQL Test Suites", accepts `.zip` only |
| search-empty | `img/SPQ-01-search-empty.png` | no match: table with no rows, no "no results" text |
| select-all | `img/SPQ-01-select-all.png` | header checkbox ticks `cm_assertions` too (its disabled box shows checked) |
| to-packages | `img/SPQ-01-to-packages.png` | "Mapping Packages" dialog with All Packages + one package and a green Assign button; no Cancel/close button (close by clicking outside) |
| delete-confirm | `img/SPQ-01-delete-confirm.png` | "Delete It? / Are you sure you want to delete it?" No / Yes (on the `ZZ capture` row) |
| created | `img/SPQ-02-created.png` | the list after SPQ-02 Create: toast "SPARQL Test Suite created", new row |
| empty | `img/SPQ-01-empty.png` | empty project "ZZ capture empty project" (non-admin user `zz-capture`): as search-empty — tabs, search, Import, Add, "To Packages" bar, header row, pagination; no rows, no message. `GET /sparql_test_suites?project=…&page=0` 200. 44 interactive nodes (`captures/SPQ-01-empty.json`). |
| no-project | `img/SPQ-01-no-project.png` | user with no session project: `GET /sparql_test_suites?page=0` without `project` returns every project's suites (200), `GET /mapping_packages?page=0` returns 424 and the page is sent to `/424` (SHELL-06). |

API calls on load: `GET /sparql_test_suites?project=…&page=0`, `GET /mapping_packages?project=…`
(for the Packages column and the assign dialog), then **one `GET /sparql_test_suites/{id}/file_resources`
per row** (all 200).

## Observations

- Every row fetches all of its queries when the table mounts, not when it is expanded
  (`file-collection-list-table.js:58`, `rowsPerPage: -1`): for `cm_assertions` that is 917 query
  documents with full content on every visit of the list.
- `cm_assertions` is protected only in the UI: its row checkbox is disabled and it is hidden from the
  suite selector of the package form (`api/sparql-test-suites/index.js:40`), but select-all ticks it
  (FIND-074) and the row menu still offers Edit and Delete for it.
- The row menu has no "View": `handleViewAction` exists but no button calls it
  (`list-file-collection-actions.js:25`), so SPQ-04 is reachable only by URL.
- After a delete the page does a full `window.location.reload()` (`list-file-collection-actions.js:45`).
- The Type of a suite (CM Assertions / Integration Tests / Other) is not shown in the list.
- The search is client-side on title only; sorting is client-side.
