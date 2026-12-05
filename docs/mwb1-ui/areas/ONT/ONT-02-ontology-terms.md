# ONT-02 Ontology terms

| | |
|---|---|
| Route | `/app/ontology-terms` |
| Reached from | Source & Target tab "Ontology Terms" (ONT-01.E03, ONT-06.E03); HOME-01.E04 "Use"; back links of ONT-03/04/05; ONT-05 after Delete; ONT-11 after Create (sic) |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/ontology-terms/index.js:33@6cb1672c`; table `sections/app/ontology-term/list-table.js:20@6cb1672c`; API `src/api/ontology-terms/index.js:5@6cb1672c`; backend `mapping_workbench/backend/ontology/entrypoints/api/routes.py:214@6cb1672c` (list), `:297` (discover), service `ontology/services/terms.py:134@6cb1672c` |
| Images | [`img/ONT-02.png`](../../img/ONT-02.png), `ONT-02-expanded.png`, `ONT-02-filter.png`, `ONT-02-filter-property.png`, `ONT-02-search.png`, `ONT-02-sort.png` |
| Capture | [`captures/ONT-02.json`](../../captures/ONT-02.json) and one per state |

![ONT-02](../../img/ONT-02.png)

## Purpose

Browse the classes and properties found in the project's ontology files (1016 terms: 319 classes,
697 properties) and start terms discovery again after the files change.

## Regions

1. **Shell** (SHELL-01).
2. **Source & Target tabs** (as ONT-01).
3. **Toolbar**: "Search Terms", "Filter" (type popover); "Discover Terms" on the right.
4. **Terms table**: expand chevron, Term (prefixed short form, e.g. `epo-not:ContractAmendment`),
   Type. The expanded row shows the full IRI.
5. **Pagination** (client side, 10 per page; "Showing 1-10 of 1016 items", 102 pages).

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| ONT-02.E01 | tabs | tab | Source Files | navigate | — | TDS-01 |
| ONT-02.E02 | tabs | tab | Ontology Files | navigate | — | ONT-01 |
| ONT-02.E03 | tabs | tab | Ontology Terms (selected) | — | — | — |
| ONT-02.E04 | tabs | tab | Namespaces | navigate | — | ONT-06 |
| ONT-02.E05 | toolbar | icon button | (search) | applies the typed text (disabled until the text changes) | — | — (`table-search-bar.js:34`) |
| ONT-02.E06 | toolbar | text input | Search Terms | Enter filters client side on `short_term` and `term` (IRI), case-insensitive substring; a clear (×) icon appears while a search is active | — | /search (`index.js:37`) |
| ONT-02.E07 | toolbar | button | Filter | opens the Type popover: All / CLASS / PROPERTY radio; the button turns blue when a type is set | — | /filter (`index.js:75`) |
| ONT-02.E08 | toolbar | button `#discover_button` | Discover Terms | **starts the task at once (no confirmation)**, toasts "… successfully started.", then reloads the page | `POST /ontology/tasks/discover_terms` `{project}` | ONT-02 reloaded (`index.js:41-49`, `:99`) — not clicked (rule 3) |
| ONT-02.E09 | table | sort header | TERM | sorts by `short_term` asc/desc, client side | — | /sort |
| ONT-02.E10 | table | sort header | TYPE | sorts by `type` | — | — |
| ONT-02.E11 | table | chevron (one per row) | › | expands the row to show the full IRI (`term`) | — | /expanded (`list-table.js:107`) |
| ONT-02.E12 | pagination | select | 10 (rows per page) | 5, 10, 25, 50, All | — | — |
| ONT-02.E13 | pagination | buttons | first / previous / 1…5 … 102 / next / last | page through | — | — |
| ONT-02.E14 | table | scroll region | (table body) | horizontal scroll (table min width 1200) | — | — |

No row action, no create button: the term create/edit/view routes (ONT-03, ONT-04, ONT-05) are not
linked from here, although the API object declares a Delete list action
(`api/ontology-terms/index.js:21`) that the table never renders.

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/ONT-02.png` | 10 rows, `epo-not:` terms first (insertion order) |
| expanded | `img/ONT-02-expanded.png` | `http://data.europa.eu/a4g/ontology#ContractAmendment` under the first row, blue left bar |
| filter | `img/ONT-02-filter.png` | popover "Type: ● All ○ CLASS ○ PROPERTY" |
| filter-property | `img/ONT-02-filter-property.png` | PROPERTY chosen: only properties, Filter in blue |
| search | `img/ONT-02-search.png` | "ContractAmendment" → 3 items (1 class, 2 properties), search text blue, clear × shown |
| sort | `img/ONT-02-sort.png` | sorted by Term ascending (`adms:identifier` first); the arrow points down |
| discover | — | not run: no confirmation step exists to stop at |

API on load: `GET /ontology/terms?project=…&page=0` (no limit: all 1016 terms in one response,
paginated in the browser).

## How terms and namespaces are made (discovery)

`discover_and_save_terms` (`ontology/services/terms.py:134`):

1. Parse every ontology file of the project into one rdflib graph (`:142-144`); one invalid file
   aborts the run (FIND-028).
2. Save namespaces: first the built-in defaults (`ontology/resources/default_namespaces.json`) and
   the custom namespaces (ONT-10, global to all projects), as non-discovered; then every prefix
   bound in the graph that is not already defined (`:145-154`).
3. Query classes (`rdfs:Class`, `owl:Class`), properties (`rdf:Property`, `owl:ObjectProperty`,
   `owl:DatatypeProperty`) and datatypes (`sh:datatype` of property shapes) (`:27-72`,
   `:156-158`).
4. Create or update a term per IRI with its prefixed short form, computed from the project
   namespaces (`:105-125`, `:263`). Terms are never deleted, so terms of a removed file stay.

## Observations

- The short forms come from the namespace table, not from the files. The ePO files bind the ePO
  namespace to the empty prefix `:`, and the built-in defaults bind it to `epo-not`
  (`default_namespaces.json:14`), so the 949 ePO terms appear as `epo-not:…`, while the imported
  CM rules write `epo:…` (e.g. `epo:Notice`). There is no `epo` namespace in the project (41
  namespaces, ONT-06). Effects on CM rules and SPARQL generation: see the requirements file and
  the report (finding on `epo`).
- The same IRI bound to several prefixes collapses to one: `http://data.europa.eu/m8g/` is `cv`,
  `cpov` and `cccev` in the defaults, and terms show `cccev:` (`namespaces.py:101-114`).
- The type filter and the term form offer CLASS and PROPERTY only; the backend also has
  `DATA_TYPE` (`ontology/models/term.py:17`). No such terms exist here (no SHACL shapes among the
  ontology files).
- The sort arrow points the wrong way (down for ascending): the header is given the opposite of
  the current direction (`list-table.js:43`).

## Check

Check: 60 interactive nodes = 32 page + 28 shell.

Default capture: 60 interactive nodes = 32 page nodes (4 tabs E01–E04, search button E05, input
E06, Filter E07, Discover E08, scroll region E14, 2 sort headers E09–E10, 10 chevrons E11, 11
pagination E12–E13), all matched, + 28 shell nodes (SHELL-01).
