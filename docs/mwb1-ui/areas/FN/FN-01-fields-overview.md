# FN-01 Fields and nodes: overview list

| | |
|---|---|
| Route | `/app/fields-and-nodes/overview` |
| Reached from | SHELL-01.E06 (stepper "Elements Definition"); HOME-01.E06; tab "Overview" on FN-06, FN-07, FN-08; back links of FN-02 … FN-05; FN-02 after create |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/fields-and-nodes/overview/index.js:61@6cb1672c`, table `mapping_workbench/frontend/src/sections/app/fields-registry/list-table.js:31@6cb1672c`, row actions `mapping_workbench/frontend/src/components/app/list/list-item-actions.js:17@6cb1672c`; model `mapping_workbench/backend/fields_registry/models/field_registry.py:90@6cb1672c` |
| Images | `img/FN-01.png`, `img/FN-01-expanded.png`, `img/FN-01-search.png`, `img/FN-01-filter.png`, `img/FN-01-filter-field.png`, `img/FN-01-sort.png`, `img/FN-01-row-menu.png`, `img/FN-01-delete-confirm.png`, `img/FN-01-search-zz.png` |
| Capture | [`captures/FN-01.json`](../../captures/FN-01.json) |

![FN-01](../../img/FN-01.png)

## Purpose

Browse the project's **structural elements**: the eForms SDK fields and nodes the mappings are
written against. The user searches and filters them, opens one, or goes to add one by hand or import
a whole SDK version.

## What the screen shows: fields, nodes, SDK versions, XPaths

A *structural element* (`StructuralElement`, collection `structural_elements_registry`,
`field_registry.py:90`) is one eForms SDK element in one project:

- **Node** (`element_type = "node"`, ids `ND-…`): a non-leaf XPath that groups other elements, e.g.
  `ND-Root` (`/*`), `ND-Lot` (`/*/cac:ProcurementProjectLot[cbc:ID/@schemeName='Lot']`).
- **Field** (`element_type = "field"`, ids `BT-…`, `OPP-…`, `OPT-…`): a leaf XPath that carries a
  value, e.g. `BT-01(c)-Procedure`, with a value type (`id`, `code`, `text`, …) and a legal type.
- **Parent** (`parent_node_id`): the SDK id of the enclosing node. Together with the parent, an
  element has an **absolute XPath** (from the notice root, written `/*/…`) and a **relative XPath**
  (from the parent node, e.g. `cbc:ID`).
- **Versions** (`versions`): the eForms SDK versions the element was imported from. The same
  element in two SDK versions is one record with two versions, because the record id is a hash of its
  SDK id, parent, XPaths, type and privacy data (`import_fields_registry.py:85`).

Local data: 1563 elements, all from SDK **1.13.3** (307 nodes, 1256 fields; 98 repeatable).

## Regions

1. Shell (SHELL-01).
2. Tabs Overview / Tree View / Define (shared with FN-06, FN-08).
3. Toolbar: search, Filter, Add, Import eForms XSD.
4. Table: Element (SDK id and name), Parent, Versions, Type, row actions; expandable detail row.
5. Pagination.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| FN-01.E01 | tabs | tab | Overview | current tab | — | FN-01 |
| FN-01.E02 | tabs | tab | Tree View | navigate | — | FN-08 |
| FN-01.E03 | tabs | tab | Define | navigate | — | FN-06 |
| FN-01.E04 | toolbar | icon button | (magnifier) | applies the typed search; disabled while the text equals the applied search | — (client side) | — |
| FN-01.E05 | toolbar | text input | Search | text to search; applied on Enter or E04, not while typing; matches `sdk_element_id`, `relative_xpath`, `absolute_xpath` (not the name), case-insensitive substring (`index.js:32`) | — | `FN-01/search` |
| FN-01.E06 | toolbar | icon button | (×) | clears the search; visible only when a search is applied | — | — |
| FN-01.E07 | toolbar | button | Filter | opens the Type popover; turns blue when a filter is set | — | `FN-01/filter` |
| FN-01.E08 | filter popover | radio group | Type: All / Node / Field | filters on `element_type` (client side) | — | `FN-01/filter-field` |
| FN-01.E09 | toolbar | link button | Add | navigate | — | FN-02 |
| FN-01.E10 | toolbar | link button | Import eForms XSD | navigate | — | FN-05 |
| FN-01.E11 | table | scroll region | (table) | horizontal scroll of the 1200 px table | — | — |
| FN-01.E12 | table header | sort | Element | sorts by `sdk_element_id` (client side), toggles direction | — | `FN-01/sort` |
| FN-01.E13 | table header | sort | Parent | sorts by `parent_node_id` | — | — |
| FN-01.E14 | table header | sort | Type | sorts by `element_type` | — | — |
| FN-01.E15 | row | icon button | (chevron) | expands the row: Absolute XPath, Relative XPath, Repeatable, and when present Type (value type), Legal type, Privacy code, Code list value (`list-table.js:196`) | — | `FN-01/expanded` |
| FN-01.E16 | row | icon button | Actions (…) | opens the row menu | — | `FN-01/row-menu` |
| FN-01.E17 | row menu | menu item | View | navigate | — | FN-04 |
| FN-01.E18 | row menu | menu item | Edit | navigate | — | FN-03 |
| FN-01.E19 | row menu | menu item | Delete | opens "Delete It?" | — | `FN-01/delete-confirm` |
| FN-01.E20 | confirm dialog | button | No | closes | — | — |
| FN-01.E21 | confirm dialog | button | Yes | deletes the element; CM rules that use it lose their source element (set to null, `services/api.py:115`); then navigates and reloads (see Observations) | `DELETE /fields_registry/elements/{id}` | FN-01 (reload) |
| FN-01.E22 | pagination | select | 25 (rows per page) | page size (options from `DEFAULT_ROWS_PER_PAGE_SELECTION`) | — | — |
| FN-01.E23 | pagination | buttons | first / previous / 1 … 63 / next / last | page through the list (client side) | — | — |

Repeated per row: E15, E16 (25 rows on a page).

Check: 101 interactive nodes = 73 page + 28 shell.

Detail (phase 3): the capture lists 101 interactive nodes: 73 page nodes (3 tabs, search icon and
input, Filter, Add, Import, the table region, 3 sort headers, 25 chevrons, 25 action buttons, rows
per page, 10 page buttons; all matched to E01–E23) and 28 shell nodes (SHELL-01). E06 is hidden
until a search is applied; E08, E17–E21 appear in their states.

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/FN-01.png` | 25 of 1563 elements, list order = import order (ND-Root first) |
| expanded | `img/FN-01-expanded.png` | ND-Root expanded: Absolute XPath `/*`, Relative XPath `/*`, Repeatable No |
| search | `img/FN-01-search.png` | "BT-01" applied (text turns blue, × shown): BT-01(c)-Procedure … with names under the ids |
| filter | `img/FN-01-filter.png` | popover "Type: All / Node / Field" |
| filter-field | `img/FN-01-filter-field.png` | Field selected: Filter button blue, only fields listed |
| sort | `img/FN-01-sort.png` | Element header clicked: arrow shown, list sorted by SDK id (BT-01-notice first) |
| row-menu | `img/FN-01-row-menu.png` | View / Edit / Delete |
| delete-confirm | `img/FN-01-delete-confirm.png` | "Delete It? Are you sure you want to delete it?" No / Yes (cancelled on real data) |
| search-zz | `img/FN-01-search-zz.png` | the `ZZ capture element` created in FN-02: no version, type field, row expanded |
| loading / error | not seen | `TableLoadWrapper` shows a spinner while loading and an error block if the call fails |

API on load: shell calls plus `GET /fields_registry/elements?project=…&page=0` (200), which returns
all 1563 elements in one response; search, filter, sort and paging then run in the browser
(`index.js:42`, `hooks/use-items-search.js:16`).

## Observations

- The whole registry is loaded at once and paged in the browser; fine for one SDK version (1563
  rows), heavier with several.
- Search runs only on Enter or the magnifier, and ignores the element **name**: "Procedure Legal
  Basis" finds nothing (finding).
- The Versions column cannot be sorted or filtered; there is no SDK-version filter even though the
  data model is versioned.
- Delete of the `ZZ capture element` (the only delete run): the record was removed (checked in
  Mongo), but after "Yes" the page did not settle within 30 s in the capture. The code navigates to
  `paths.app.fields_and_nodes.overview.elements`, which is an object `{create, edit, view}`, not a
  path (`list-table.js:162`), then reloads (finding). The confirm dialog does not say that CM rules
  using the element lose their source (finding).
- The table is reused from the fields registry section (`sections/app/fields-registry/list-table.js`),
  so the page title is "Fields Overview" although it lists nodes too.
