# SHC-01 SHACL test suites (list)

| | |
|---|---|
| Route | `/app/shacl-test-suites` |
| Reached from | SPQ-01.E02 (tab "SHACL Suites"); HOME-01.E14; back links of SHC-02, SHC-03, SHC-04, SHC-08; Cancel of SHC-06, SHC-07. Not in the sidebar or stepper (both go to SPQ-01) |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/shacl-test-suites/index.js:55@6cb1672c`; table `mapping_workbench/frontend/src/sections/app/file-manager/file-collection-list-table.js:235@6cb1672c`; API `mapping_workbench/frontend/src/api/shacl-test-suites/index.js:4@6cb1672c` |
| Images | `img/SHC-01.png`, `-actions`, `-import`, `-zz` (ZZ row expanded), `-delete-confirm`, `-deleted` |
| Capture | [`captures/SHC-01.json`](../../captures/SHC-01.json) and one per state |

![SHC-01](../../img/SHC-01.png)

## Purpose

The list of the project's SHACL test suites (collections of SHACL shape files used to validate the
RDF a mapping package produces). Same page as SPQ-01 with the SHACL API; the project holds one
imported suite, `epo`, with one shape file `ePO_core_shapes.ttl` (343 kB).

## Regions

Same as SPQ-01: Quality Control tabs, toolbar (search, "Import SHACL Test Suites", Add), suite table
(To Packages, checkbox, chevron, Title, Packages, Created, "…"), pagination.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| SHC-01.E01 | Tabs | tab | SPARQL Suites | router push | — | SPQ-01 |
| SHC-01.E02 | Tabs | tab | SHACL Suites | current tab | — | SHC-01 |
| SHC-01.E03 | Toolbar | text input + icon | Search | client-side title filter | — | — |
| SHC-01.E04 | Toolbar | button | Import SHACL Test Suites | opens the ZIP import dialog | — | SHC-01/import |
| SHC-01.E05 | Toolbar | link button | Add | navigate | — | SHC-02 |
| SHC-01.E06 | Table | button (disabled until a row is checked) | To Packages | assign dialog, as SPQ-01.E22–E23 (replaces the package's SHACL suite list) | `POST /shacl_test_suites/assign_mapping_packages` | — |
| SHC-01.E07 | Header | checkbox | (select all) | selects all rows (every row is selectable here) | — | — |
| SHC-01.E08 | Header | sort label | Title | client-side sort | — | — |
| SHC-01.E09 | Header | sort label | Created | client-side sort | — | — |
| SHC-01.E10 | Row | checkbox | (row) | selects for E06 | — | — |
| SHC-01.E11 | Row | icon button | chevron | expands: description + one line per shape file with "Edit" | — | SHC-01/zz |
| SHC-01.E12 | Row | icon button | "…" | row menu E13–E16 | — | SHC-01/actions |
| SHC-01.E13 | Row menu | item | Upload | "Upload Files" dialog for the suite | `POST /shacl_test_suites/{id}/file_resources` | — |
| SHC-01.E14 | Row menu | item | Assets | navigate | — | SHC-05 |
| SHC-01.E15 | Row menu | item | Edit | navigate | — | SHC-03 |
| SHC-01.E16 | Row menu | item | Delete | "Delete It?" confirm; Yes deletes suite, shapes and package links, then full reload | `DELETE /shacl_test_suites/{id}` | SHC-01 |
| SHC-01.E17 | Expanded row | button | Edit (per shape file) | navigate | — | SHC-07 |
| SHC-01.E18 | Pagination | select | rows per page | page size | — | — |
| SHC-01.E19 | Pagination | buttons | first / previous / 1 / next / last | paging | — | — |
| SHC-01.E20 | Import dialog | dropzone | ZIP archive with SHACL Test Suites | imports each ZIP | `POST /shacl_test_suites/tasks/import` | SHC-01 |
| SHC-01.E21 | Import dialog | icon button | × | close | — | — |

Not acted on: E20 (import) and E06/Assign on real data. E16 was confirmed on the ZZ suite only.

Check: 48 interactive nodes = 20 page + 28 shell.

Detail (phase 3): 48 interactive nodes: 20 page nodes (E01–E12, E18–E19, scroll container), all
matched; 28 shell nodes.

## States

| State | Image | Notes |
|---|---|---|
| default | `img/SHC-01.png` | suite `epo`, linked to the eForms package; its checkbox is enabled (no protected suite here) |
| actions | `img/SHC-01-actions.png` | Upload / Assets / Edit / Delete |
| import | `img/SHC-01-import.png` | "Import SHACL Test Suites", `.zip` only |
| zz | `img/SHC-01-zz.png` | `ZZ capture SHACL suite` expanded: description, "ZZ capture shape" with Edit |
| delete-confirm | `img/SHC-01-delete-confirm.png` | "Delete It?" on the ZZ row |
| deleted | `img/SHC-01-deleted.png` | after Yes: `DELETE /shacl_test_suites/{zz}` 200, page reloaded, only `epo` left |

## Observations

- As SPQ-01: every row loads all its shape files (with content — 343 kB for `epo`) on mount; no
  View action; full reload after delete; select-all, sorting and search are client-side.
- SHACL suites have no Type field (`hasFileCollectionType` is not set, `api/shacl-test-suites/index.js:17`).
- The SHACL list is reached only through the tab on SPQ-01 or HOME-01 step 11; the shell's "Quality
  Control" entries open SPQ-01.
