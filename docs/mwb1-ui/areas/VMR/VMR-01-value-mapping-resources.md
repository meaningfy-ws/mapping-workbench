# VMR-01 Value mapping resources: list ("Vocabulary Resources")

| | |
|---|---|
| Route | `/app/value-mapping-resources` (after create: `?id=<new>`, ignored) |
| Reached from | tab "Vocabulary Resources" of the Technical Mappings tabs (`sections/app/technical-mappings/index.js:14`, on TM pages); HOME-01.E12 and HOME-01.E18; back links VMR-02.E01, VMR-03.E01, VMR-04.E01, VMR-08.E01; breadcrumb VMR-05.E04; Cancel on VMR-02/03/06/07. Not in the sidebar (SHELL-01) |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/value-mapping-resources/index.js:54@6cb1672c`; table `mapping_workbench/frontend/src/sections/app/file-manager/file-collection-list-table.js:235@6cb1672c` (shared with SPARQL and SHACL suite lists); row actions `mapping_workbench/frontend/src/components/app/list/list-file-collection-actions.js:12@6cb1672c` |
| Images | `img/VMR-01.png`, `-row-menu`, `-row-upload`, `-delete-confirm`, `-expanded`, `-with-zz`, `-zz-deleted` |
| Capture | [`captures/VMR-01.json`](../../captures/VMR-01.json) |

![VMR-01](../../img/VMR-01.png)

## Purpose

List the project's value-mapping resource collections (folders of CSV/JSON lookup files used by the
RML mappings), create one, upload files into one, and assign collections to mapping packages.

## Regions

1. **Technical Mappings tabs**: Mapping Rules (`/app/triple-map-fragments`), Vocabulary Resources (this page).
2. **Toolbar**: search (left); Add (right). No import.
3. **Table card**: "To Packages"; columns select / expand, Title, Packages, Created, "…".
4. **Expanded row**: description and every file of the collection, each with Edit only.
5. **Pagination**.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| VMR-01.E01 | tabs | tab | Mapping Rules | navigate | — | `/app/triple-map-fragments` (TM) |
| VMR-01.E02 | tabs | tab | Vocabulary Resources | current | — | VMR-01 |
| VMR-01.E03 | toolbar | icon button + input | Search | client-side filter on title | — | — |
| VMR-01.E04 | toolbar | link button `#add_button` | Add | navigate | — | VMR-02 |
| VMR-01.E05 | table | button | To Packages | as TDS-01.E08 (same `MappingPackagesBulkAssigner`) | `POST /resource_collections/assign_mapping_packages` — not run | dialog |
| VMR-01.E06 | header | checkbox | (select all) | select page | — | — |
| VMR-01.E07 | header | sort headers | Title, Created | client-side sort | — | — |
| VMR-01.E08 | row | checkbox | (select row) | bulk selection | — | — |
| VMR-01.E09 | row | icon button `#expand_button` | (chevron) | shows the collection's files (state `expanded`) | files fetched on load per row | — |
| VMR-01.E10 | row | icon button "Actions" | … | row menu (state `row-menu`) | — | menu |
| VMR-01.E11 | row menu | menu item | Upload | "Upload Files" dialog for this collection (state `row-upload`): Format CSV / JSON (default JSON), dropzone accepts any file | `POST /resource_collections/{id}/file_resources` per file | dialog |
| VMR-01.E12 | row menu | menu item `#resources_button` | Assets | navigate | — | VMR-05 |
| VMR-01.E13 | row menu | menu item `#edit_button` | Edit | navigate | — | VMR-03 |
| VMR-01.E14 | row menu | menu item `#delete_button` | Delete | "Delete It?" No / Yes (state `delete-confirm`); Yes deletes and does a full page reload | `DELETE /resource_collections/{id}` | VMR-01 |
| VMR-01.E15 | expanded row | button | Edit (per file) | navigate | — | VMR-07 |
| VMR-01.E16 | pagination | select + buttons | rows per page, first/prev/page/next/last | client side | — | — |

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/VMR-01.png` | one collection "Default" (created with the package import), in the package |
| row-menu | `img/VMR-01-row-menu.png` | Upload, Assets, Edit, Delete — no View |
| row-upload | `img/VMR-01-row-upload.png` | "Upload Files", Format JSON |
| delete-confirm | `img/VMR-01-delete-confirm.png` | on "Default"; cancelled |
| expanded | `img/VMR-01-expanded.png` | "Default" open: its 56 JSON files (form-type.json, requirement-stage.json, …), Edit only |
| with-zz | `img/VMR-01-with-zz.png` | "ZZ capture VMR collection" added, expanded |
| zz-deleted | `img/VMR-01-zz-deleted.png` | after Delete → Yes on the ZZ row: `DELETE` 200, list back to "Default" |
| empty | not reachable | the project always has "Default" |

## Observations

- The section is labelled three ways: "Value Mapping Resources" (page titles, breadcrumbs, HOME-01),
  "Vocabulary Resources" (tab), "Resource Manager"/"Assets" (file manager). The HOME-01 guide says
  CSV, JSON and XML; the UI offers CSV and JSON only (`api/resource-collections/file-resources/index.js:12`).
- No View in the row menu, so VMR-04 is reachable by URL only; TDS-01 has View but no "Assets".
- Unlike TDS-01, file rows have no Delete in the expanded panel.
- The `Default` collection's `file_resources` array is empty in the API while 56 files point to it
  (`GET /resource_collections` vs `GET /resource_collections/{id}/file_resources`).

Check: 47 interactive nodes = 19 page + 28 shell.

Detail: the default capture lists 47 interactive nodes: 19 page nodes (2 tabs, search icon + input,
Add, To Packages, table region, select all, 2 sort headers, row checkbox, chevron, actions, 6
pagination controls — matched to E01–E16) and 28 shell nodes (SHELL-01).
