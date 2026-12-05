# CM-01 Conceptual mapping rules: overview

| | |
|---|---|
| Route | `/app/conceptual-mapping-rules/overview` |
| Reached from | SHELL stepper "Conceptual Mappings"; HOME-01.E09; CM tab "Overview" (CM-05.E01, CM-06.E01); back links CM-02.E01, CM-03.E01, CM-04.E01; CM-08 breadcrumb; redirect after create (CM-02) |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/conceptual-mapping-rules/overview/index.js:45@6cb1672c`, table `sections/app/conceptual-mapping-rule/list-table.js:930@6cb1672c` (row `:633`, cell dialogs `:70`, `:373`, `:484`), tabs `sections/app/conceptual-mapping-rule/conceptual-mapping-tabs.js:6@6cb1672c`, search `sections/components/table-search-bar.js:10@6cb1672c`, client-side filter/sort/paging `hooks/use-items-search.js:3@6cb1672c` |
| Images | `img/CM-01.png` (full page) and the states below |
| Capture | `captures/CM-01.json` |

![CM-01](../../img/CM-01.png)

## Purpose

The working list of all conceptual mapping (CM) rules of the session project: one row per rule,
showing which source field or node maps to which ontology class path and property path, and which
technical artefacts (RML triple map, mapping package, SPARQL assertions) and notes hang off it. From
here the user opens, edits, deletes and links rules, and starts the two generators (SHACL shapes,
CM assertion queries).

## The CM rule as the screens show it

A CM rule (`ConceptualMappingRule`, collection `conceptual_mapping_rules`,
`mapping_workbench/backend/conceptual_mapping_rule/models/entity.py:157@6cb1672c`) binds one
**source structural element** (a field `BT-…` or a node `ND-…` from the fields registry, CM-02
"Structural Element") to a **target ontology fragment**, written as two paths:

| Field (model) | Shown as | Meaning / example (rule 6, `6b140b8eeb687b428af7d9e9`) |
|---|---|---|
| `source_structural_element` (link) | "Conceptual Field/Group", "Field ID", "Structural Element" | the eForms element; `ND-Root` (`/*`) |
| `xpath_condition` | "XPath condition" / "XQuery" | extra XPath predicate under which the rule applies; `/*/cbc:NoticeTypeCode/@listName='consultation'` |
| `min_sdk_version`, `max_sdk_version` | "Min XSD", "Max XSD" | eForms **SDK** version range the rule is valid for (`1.13` – open); labelled XSD in the UI |
| `target_class_path` | "Ontology Fragment Class path" | chain of classes/datatypes separated by ` / `; `epo-not:PreMarketConsultationNotice`; for fields e.g. `epo:Procedure / rdf:langString` |
| `target_property_path` | "Ontology Fragment Property path" | SPARQL-like path from `?this` to `?value`; `?this a epo-not:PreMarketConsultationNotice .`, `?this dct:description ?value .` |
| `target_*_path_terms_validity`, `terms_validity` | green/red terms in Detailed View, "Target" in the expanded row, Terms filter | result of checking every prefixed term against the project's ontology terms; set on save (`services/api.py:121`) |
| `mapping_groups` (links to `mapping_groups`) | nowhere (finding FIND-117) | the technical grouping (`MG-…`, class URI, iterator XPath) used by RML generation |
| `triple_map_fragment` (link) | "RML Triple Map" ✓/✗ | the generic triple map fragment implementing the rule |
| `refers_to_mapping_package_ids` | "Mapping Package" chips | packages the rule belongs to |
| `sparql_assertions` (links) | "SPARQL assertions" | SPARQL ASK tests that check the rule |
| `status` | CM-06 Status select; free text in CM-02/03 | review workflow, 12 values (`CMRuleStatus`, `entity.py:68`): Under development → For internal review → … → Approved by OP (Accepted) / Change requested by OP |
| `mapping_notes`, `editorial_notes`, `feedback_notes` | "Notes" count, Notes dialog, note cards in CM-02/03, CM-06 dialogs | comment lists; each note: `title`, `comment`, `priority` (high/normal/low), `created_at/by` (`entity.py:48`) |
| `sort_order` | "CM Rule Order" | position of the rule in the imported CM spreadsheet; not set for rules created in the UI (FIND-129) |

Data on this run: 1226 rules, all in the one package; 490 have a mapping note, none an editorial
or feedback note; none has a status, a triple map fragment or SPARQL assertion links (the 917 CM
assertion queries exist but are not linked back to rules); all 1226 link to one of 267 mapping
groups; 404 have an XPath condition, 416 a min SDK version; `terms_validity` is null on all imported
rules (never checked).

## Regions

1. **Shell** (SHELL-01), stepper stage "Conceptual Mappings" highlighted.
2. **CM tabs**: Overview, In development (CM-05), In review (CM-06). Groups (CM-07) and the task page (CM-08) have no tab.
3. **Toolbar**: search, Filter (popover), Generate SHACL, Add, Generate CM Assertions Queries.
4. **Table card**: Detailed View switch, the rule table (12 columns), pagination (25 per page by default).
5. **Dialogs**: Generate SHACL, Notes, RML triple map, Mapping packages, SPARQL assertions, delete confirmation.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| CM-01.E01 | tabs | tab | Overview | current tab | — | CM-01 (`conceptual-mapping-tabs.js:8`) |
| CM-01.E02 | tabs | tab | In development | navigate | — | CM-05 |
| CM-01.E03 | tabs | tab | In review | navigate | — | CM-06 |
| CM-01.E04 | toolbar | icon button (submit) | (search) | applies the typed text; disabled while the text equals the applied search | — | same list, filtered |
| CM-01.E05 | toolbar | text input | Search | client-side "contains" search on SDK element id, class path, property path (`overview/index.js:50`); applied on Enter or E04, not while typing | — (list already loaded) | `img/CM-01-search.png` |
| CM-01.E06 | toolbar | icon button | (clear ×) | visible only when a search is applied; clears it | — | — |
| CM-01.E07 | toolbar | button | Filter | opens the Terms filter popover; turns blue when a filter is set | — | popover `img/CM-01-filter.png` |
| CM-01.E08 | Filter popover | radio group | Terms: All / Valid / Invalid | meant to filter by `terms_validity`; has **no effect** (FIND-115) | — | `img/CM-01-filter-valid.png` |
| CM-01.E09 | toolbar | button `#generate_shacl_button` | Generate SHACL | opens the SHACL Shapes Generator dialog | — | dialog E27–E29 |
| CM-01.E10 | toolbar | link button `#add-mapping-rules-button` | Add | navigate | — | CM-02 |
| CM-01.E11 | toolbar | link button `#generate_button` | Generate CM Assertions Queries | navigate | — | CM-08 |
| CM-01.E12 | table card | switch | Detailed View (on by default) | on: class and property paths in coloured boxes with valid terms green, unknown red; off: last 35 characters of each path, prefixed "…" (`list-table.js:753–776`) | — | `img/CM-01-compact.png` |
| CM-01.E13 | table header | sort header | CM Rule Order | client-side sort by `sort_order` (first click ascending); the only sortable column | — | — |
| CM-01.E14 | row | icon button (chevron) | — | expands the row: **Source** (Field/Node ID, Field Name, Absolute XPath) and, when terms were checked, **Target** (class path, property path) | — | `img/CM-01-row-expanded.png`, `img/CM-01-zz-row-expanded.png` |
| CM-01.E15 | row, Conceptual Field/Group | link (no href, click only) | SDK element id (e.g. `ND-Root`), field name below | opens the rule's view page; not keyboard-reachable, so not in the capture's node list | GET `/conceptual_mapping_rules/{id}` on arrival | CM-04 (`list-table.js:656`) |
| CM-01.E16 | row, RML Triple Map | icon button (on row hover) | (edit) | opens "Mapping Rule Triple Map Fragment" dialog (E30–E34) | GET `/generic_triple_map_fragments/{id}` when the rule has one | `img/CM-01-triple-map-dialog.png` |
| CM-01.E17 | row, RML Triple Map | icon button (on hover, only if a fragment is linked) | (info) | dialog listing the linked fragment's URI | — | — (no rule has one in this data) |
| CM-01.E18 | row, Mapping Package | icon button (on hover) | (edit) | opens "Mapping Rule Packages" dialog (E35–E36) | — | `img/CM-01-packages-dialog.png` |
| CM-01.E19 | row, SPARQL assertions | icon button (on hover) | (edit) | opens "SPARQL Assertions" dialog (E37–E38) | — | `img/CM-01-sparql-dialog.png` |
| CM-01.E20 | row, Notes | text button | note count (only when > 0) | opens the read-only Notes dialog: Mapping, Editorial, Feedback notes, colour by priority | — (from the loaded row) | `img/CM-01-notes.png` |
| CM-01.E21 | row | icon button (…) "Actions" | — | opens the row menu | — | `img/CM-01-row-actions.png` |
| CM-01.E22 | row menu | menu item | Edit | navigate | — | CM-03 |
| CM-01.E23 | row menu | menu item | Delete | opens "Delete It?" confirmation (E39–E40) | — | `img/CM-01-delete-confirm.png` |
| CM-01.E24 | pagination | select | rows per page (5, 10, 25, 50, All) | client-side page size | — | `img/CM-01-rows-per-page.png` |
| CM-01.E25 | pagination | buttons | first, previous, page numbers, next, last | client-side paging; "Showing 1-25 of 1226 items" | — | — |
| CM-01.E26 | below table | link button | Create Conceptual Rule | shown when the list is empty — and also while it is still loading (`overview/index.js:175`) | — | CM-05 with `?add=1` (opens the add drawer) — `img/CM-01-loading.png` |
| CM-01.E27 | SHACL dialog | select | Mapping Package (optional) | package whose resources are used; empty = all project resources | GET `/mapping_packages` | `img/CM-01-generate-shacl.png` |
| CM-01.E28 | SHACL dialog | checkbox | Close SHACL Shapes (on) | sends `close_shacl` | — | — |
| CM-01.E29 | SHACL dialog | button | Generate | starts the task "Generate SHACL Shapes [for <package>]" (not clicked: background task) | POST `/conceptual_mapping_rules/generate_shacl_shapes` (API-CONCEPTUAL-MAPPING-RULES-19) | toast; task in `/app/tasks` |
| CM-01.E30 | RML dialog | select | Triple Map Fragment | lists the 86 generic fragments by URI; choosing one loads it | GET `/generic_triple_map_fragments/{id}` | — |
| CM-01.E31 | RML dialog | switch | Update content | shown once a fragment is chosen; reveals E32–E33 | — | — |
| CM-01.E32 | RML dialog | select | Format | fragment format (Turtle, …) | — | — |
| CM-01.E33 | RML dialog | code area | Content | the fragment's RML text (Yup max 2048, never enforced: the form has no submit) | — | — |
| CM-01.E34 | RML dialog | button | Update | links the chosen fragment to the rule; with E31 on, also saves the fragment's format and content | PATCH `/conceptual_mapping_rules/{id}` `{triple_map_fragment}`; PATCH `/generic_triple_map_fragments/{id}` | closes; toast |
| CM-01.E35 | Packages dialog | checkboxes | All Packages; one per package | choose the rule's packages | — | — |
| CM-01.E36 | Packages dialog | button | Update | saves the package list | PATCH `/conceptual_mapping_rules/{id}` `{refers_to_mapping_package_ids}` | closes; toast |
| CM-01.E37 | SPARQL dialog | multi-select | SPARQL Test File Resources | choose CM-assertion queries (`type=cm_assertion`, 917 available) | GET `/sparql_test_suites/project/file_resources?type=cm_assertion` (API-SPARQL-TEST-SUITES-08) | — |
| CM-01.E38 | SPARQL dialog | button | Update | saves the links | PATCH `/conceptual_mapping_rules/{id}` `{sparql_assertions}` | closes; toast |
| CM-01.E39 | delete confirm | button | No | closes | — | — |
| CM-01.E40 | delete confirm | button | Yes | deletes the rule (and its CM group, if any) and reloads the overview | DELETE `/conceptual_mapping_rules/{id}` (API-CONCEPTUAL-MAPPING-RULES-05) | CM-01 (`components/app/list/list-item-actions.js:43`) — `img/CM-01-deleted.png` |

Non-interactive columns: CM Rule Order value, Min XSD, Max XSD, class and property paths, RML ✓/✗,
package chips, SPARQL assertion titles.

API calls on load: `GET /conceptual_mapping_rules?project=…&page=0` (all 1226 rules, no limit,
2.7 MB, ~4 s), `GET /generic_triple_map_fragments`, `GET /mapping_packages`,
`GET /sparql_test_suites/project/file_resources?type=cm_assertion` (all 917), plus the shell calls;
all 200. Searching, filtering, sorting and paging are done in the browser.

Check: 120 interactive nodes = 92 page + 28 shell.

Detail (phase 3): the default capture at 1600 px lists 120 interactive nodes: 92 page nodes, all
matched (E01–E03 tabs; E04, E05, E07, E09, E10, E11; E12; the table's scroll region; E13; 25 × E14;
19 × E20 — rows without notes have none; 25 × E21; 11 × E24/E25) and 28 shell nodes (SHELL-01).
E15–E19 are not in the default count: E15 has no href (not focusable), E16–E19 only render on row
hover (they appear in the dialog-state captures).

## States

| State | Image | Notes |
|---|---|---|
| default | `img/CM-01.png` | Detailed View on, 25 rows, sorted by `sort_order` from the server. |
| loading | `img/CM-01-loading.png` | skeleton rows and, wrongly, the empty-state button "Create Conceptual Rule" (FIND-130). |
| search applied | `img/CM-01-search.png` | "BT-24" + Enter → 1 rule. |
| Filter popover | `img/CM-01-filter.png` | Terms: All / Valid / Invalid. |
| Filter = Invalid / Valid | `img/CM-01-filter-invalid.png`, `img/CM-01-filter-valid.png` | list unchanged; with Valid the (invalid) ZZ rule stays listed (FIND-115). |
| sorted | `img/CM-01-sorted.png` | ascending; the arrow points down (cosmetic). |
| Detailed View off | `img/CM-01-compact.png` | paths truncated to the last 35 characters. |
| row expanded + hover | `img/CM-01-row-expanded.png` | Source block; hover edit buttons in RML / Package / SPARQL cells. |
| row expanded, terms checked | `img/CM-01-zz-row-expanded.png` | the ZZ capture rule: unknown term `adms:schemeAgency` in red; Target block present. |
| Notes dialog | `img/CM-01-notes.png` | rule 0: one mapping note; empty Editorial/Feedback sections. |
| row menu | `img/CM-01-row-actions.png` | Edit, Delete. |
| delete confirmation | `img/CM-01-delete-confirm.png` | "Delete It? Are you sure you want to delete it?" No / Yes (on the ZZ clone). |
| after delete | `img/CM-01-deleted.png` | list reloaded; toast. |
| SHACL dialog | `img/CM-01-generate-shacl.png` | not submitted. |
| RML triple map dialog | `img/CM-01-triple-map-dialog.png` | empty select (no fragment linked). |
| Packages dialog | `img/CM-01-packages-dialog.png` | All Packages + the one package, both ticked. |
| SPARQL assertions dialog | `img/CM-01-sparql-dialog.png` | empty selector. |
| rows per page menu | `img/CM-01-rows-per-page.png` | 5, 10, 25, 50, All. |
| empty | `img/CM-01-empty.png` | empty project "ZZ capture empty project" (non-admin user `zz-capture`): tabs, search, Filter, Generate SHACL, Add, Generate CM Assertions Queries stay; no table, an info box "No Data !" and E26 "Create Conceptual Rule". `GET /conceptual_mapping_rules?project=…&page=0` 200. 38 interactive nodes (`captures/CM-01-empty.json`). |
| no-project | `img/CM-01-no-project.png` | user with no session project: no stepper, skeleton rows that never resolve (no rules request is sent) and E26 under them. |

## Observations

- The three cell editors (RML, packages, SPARQL) write to the rule immediately with PATCH; there is no
  undo and no confirmation. They only appear on hover, so they cannot be reached by keyboard.
- The Terms filter does nothing (FIND-115), and the Detailed View paints every never-checked path
  green (FIND-116): with the imported data, all 1226 rules look valid although none was checked.
- The column "Conceptual Field/Group" never shows a group (FIND-117); the mapping groups that every
  rule links to are invisible on all CM screens.
- Rules created in the UI have no `sort_order`, so they sort before rule 0 and their "CM Rule Order"
  cell is empty (FIND-129).
- "Min XSD / Max XSD" hold eForms SDK versions (FIND-128).
- The whole rule set (2.7 MB) and all 917 SPARQL resources are loaded on every visit (FIND-130).
- After a delete, the row action pushes an object instead of a path (`list-table.js:819`); Next.js
  logs "Unknown key passed via urlObject into url.format: index / create" but lands on the overview.
- "Generate CM Assertions Queries" sits next to "Add" as a primary button although it replaces all
  CM assertion queries of the project (see CM-08, FIND-124).
