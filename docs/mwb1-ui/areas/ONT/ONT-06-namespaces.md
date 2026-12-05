# ONT-06 Namespaces

| | |
|---|---|
| Route | `/app/ontology-namespaces` |
| Reached from | Source & Target tab "Namespaces" (ONT-01.E04, ONT-02.E04); back links of ONT-07, ONT-08, ONT-09, ONT-11; ONT-07 after Create; ONT-09 after Delete |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/ontology-namespaces/index.js:23@6cb1672c` (left half); right half is the page component of ONT-10, imported as a component (`index.js:20`, `:70`); tables `sections/app/ontology-namespace/list-table.js:20@6cb1672c`, `sections/app/ontology-namespace-custom/list-table.js:20@6cb1672c`; row menu `components/app/list/list-item-actions.js:17@6cb1672c`; backend `ontology/entrypoints/api/routes.py:47@6cb1672c` (namespaces), `:137` (custom) |
| Images | [`img/ONT-06.png`](../../img/ONT-06.png), `ONT-06-search.png`, `ONT-06-row-actions.png`, `ONT-06-delete-confirm.png`, `ONT-06-deleted.png` |
| Capture | [`captures/ONT-06.json`](../../captures/ONT-06.json) and one per state |

![ONT-06](../../img/ONT-06.png)

## Purpose

See the prefix → IRI table of the project (41 namespaces, made by terms discovery) and keep the
custom namespaces that discovery adds to every project. The table is what turns IRIs into short
terms (ONT-02), checks the prefixes written in CM rules, and writes the `PREFIX` lines of
generated SPARQL assertions.

## Regions

1. **Shell** (SHELL-01).
2. **Source & Target tabs** (Namespaces selected).
3. **Left: "Ontology Namespaces"**: search; table Prefix, URI, Syncable, row menu "…"; pagination
   (25 per page, 2 pages).
4. **Right: "Custom Namespaces"** (ONT-10 embedded): search, "Add"; table Prefix, URI, row menu;
   pagination. Empty here (0 custom namespaces).

## Active elements

Left (project namespaces):

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| ONT-06.E01 | tabs | tab | Source Files | navigate | — | TDS-01 |
| ONT-06.E02 | tabs | tab | Ontology Files | navigate | — | ONT-01 |
| ONT-06.E03 | tabs | tab | Ontology Terms | navigate | — | ONT-02 |
| ONT-06.E04 | tabs | tab | Namespaces (selected) | — | — | — |
| ONT-06.E05 | left | icon button + text input | (search) / Search | Enter filters client side on prefix and URI | — | /search (`index.js:25`, `:51`) |
| ONT-06.E06 | left table | scroll region | (table) | the table has min width 1200 in a half-width column: Syncable and the row menu are off to the right, reached by horizontal scroll | — | — (`list-table.js:72`) |
| ONT-06.E07 | left table | sort headers | PREFIX, URI | client-side sort | — | — |
| ONT-06.E08 | left table | switch (disabled, one per row) | Syncable | shows `is_syncable`; read only | — | — |
| ONT-06.E09 | left table | menu button (one per row) | … (Actions) | opens View / Edit / Delete | — | /row-actions |
| ONT-06.E10 | row menu | menu item | View | navigate | — | ONT-09 |
| ONT-06.E11 | row menu | menu item | Edit | navigate | — | ONT-08 |
| ONT-06.E12 | row menu | menu item | Delete | opens "Delete It?" (No / Yes); Yes deletes and toasts "Deleted" | `DELETE /ontology/namespaces/{id}` | /delete-confirm, /deleted (`list-table.js:34-44`) |
| ONT-06.E13 | left | pagination | 25 / first / prev / 1 / 2 / next / last | page through | — | — |

Right (custom namespaces, same elements as ONT-10):

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| ONT-06.E14 | right | icon button + text input | (search) / Search | filter on prefix and URI | — | — |
| ONT-06.E15 | right | link button `#add_namespace_button` | + Add | navigate | — | ONT-11 |
| ONT-06.E16 | right table | scroll region, sort headers | PREFIX, URI | client-side sort | — | — |
| ONT-06.E17 | right table | menu button (one per row) | … | Delete only (ONT-10.E05) | `DELETE /ontology/namespaces_custom/{id}` | — |
| ONT-06.E18 | right | pagination | 25 / first / prev / next / last | — | — | — |

No "Add" for project namespaces: ONT-07 is not linked.

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/ONT-06.png` | 25 of 41 namespaces (xsd, xml, owl, rdf, …); custom table empty |
| search | `img/ONT-06-search.png` | "zzcapture" in both searches: 1 row each (ZZ records); the left table is scrolled horizontally |
| row-actions | `img/ONT-06-row-actions.png` | the row menu: View, Edit, Delete |
| delete-confirm | `img/ONT-06-delete-confirm.png` | "Delete It? Are you sure you want to delete it?" No / Yes (ZZ row) |
| deleted | `img/ONT-06-deleted.png` | after Yes: toast "Deleted", but the deleted row and the open menu are **still shown** |
| empty (right) | `img/ONT-06.png` | custom table with headers only, no "no data" text |

API on load: `GET /ontology/namespaces_custom?page=0`, `GET /ontology/namespaces?project=…&page=0`.

## The 41 namespaces of the project

Defaults from `ontology/resources/default_namespaces.json` (xsd, xml, owl, rdf, rdfs, skos,
skosxl, shacl, dct, epd, locn, person, `epo-not`, cv, cpov, cccev) plus the prefixes bound in the
six ePO files (brick, csvw, dc, dcat, …, adms, at-voc, at-voc-new) and one with an **empty
prefix** for `http://data.europa.eu/a4g/ontology#` (the files' `@prefix :`). There is no `epo`.

## Observations

- Delete from the list does not refresh the table: the handler calls `onPageChange('', 0)` and never
  reloads the items (`list-table.js:34-44`); the row stays until the page is reloaded.
- Syncable is shown but cannot be changed here, and its meaning is not explained: a non-syncable
  namespace keeps its IRI when discovery runs (`namespaces.py:46`).
- The browser title is "App: Custom Namespaces List": the embedded ONT-10 page sets its own `<Seo>`
  after this page's (`ontology-namespaces-custom/index.js:27`).
- React warns "Received `true` for a non-boolean attribute `item`" (`index.js:40`, `<Grid … item>`
  on a Grid2) — console only.

## Check

Check: 105 interactive nodes = 77 page + 28 shell.

Default capture: 105 interactive nodes = 77 page nodes (4 tabs, 2 search buttons, Add, 2 inputs,
2 scroll regions, 4 sort headers, 25 row menus + 25 Syncable switches, 7 left pagination, 5 right
pagination), all matched, + 28 shell nodes (SHELL-01).
