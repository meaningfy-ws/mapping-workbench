# CM-05 Conceptual mapping rules: in development (rule editor)

| | |
|---|---|
| Route | `/app/conceptual-mapping-rules/develop` (`?add=1` opens the add drawer) |
| Reached from | side menu "Conceptual Mappings" (SHELL-01); HOME-01.E08 "Create"; CM tab "In development" (CM-01.E02, CM-06.E02); CM-01.E26 "Create Conceptual Rule" (`?add=1`) |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/conceptual-mapping-rules/develop/index.js:33@6cb1672c`, table `sections/app/conceptual-mapping-rule/develop/list-table.js:127@6cb1672c`, drawer `sections/app/conceptual-mapping-rule/develop/add-edit-drawer.js:28@6cb1672c`, fragment editor `sections/app/conceptual-mapping-rule/develop/ontology_fragment_editor.js:6@6cb1672c` |
| Images | `img/CM-05.png` (full page) and the states below |
| Capture | `captures/CM-05.json` |

![CM-05](../../img/CM-05.png)

## Purpose

The rule editor for the mapping author: a compact, sortable table of all rules showing source
(field id, absolute XPath, XPath condition), SDK range and target paths, with a side drawer to add
or edit a rule quickly, optionally composing the target paths by picking ontology terms
(class → property → class/datatype …) instead of typing them.

## Regions

1. Shell; CM tabs (In development selected).
2. Toolbar: search ("Search Terms"), Add.
3. Table: 7 sortable columns + row menu; pagination.
4. Drawer (right): "Create Item" / "Edit Item" form.
5. Dialogs: XPath Condition viewer, delete confirmation.

## Active elements

| id | region | kind | label | does / validation | API call | leads to |
|---|---|---|---|---|---|---|
| CM-05.E01 | tabs | tab | Overview | navigate | — | CM-01 |
| CM-05.E02 | tabs | tab | In development | current | — | CM-05 |
| CM-05.E03 | tabs | tab | In review | navigate | — | CM-06 |
| CM-05.E04 | toolbar | icon button | (search) | applies the search | — | — |
| CM-05.E05 | toolbar | text input | Search Terms | client-side "contains" on field id, absolute XPath, XPath condition, min/max SDK, class path, property path (`develop/index.js:23`); Enter or E04 | — | `img/CM-05-search.png` |
| CM-05.E06 | toolbar | icon button | (clear ×) | when a search is applied | — | — |
| CM-05.E07 | toolbar | button `#add_button` | + Add | opens the drawer in create mode | — | `img/CM-05-add-drawer.png` |
| CM-05.E08 | header | sort header | Field ID | client-side sort | — | — |
| CM-05.E09 | header | sort header | Absolute XPath | sort | — | — |
| CM-05.E10 | header | sort header | XPath condition | sort | — | — |
| CM-05.E11 | header | sort header | Min XSD | sort | — | — |
| CM-05.E12 | header | sort header | Max XSD | sort | — | — |
| CM-05.E13 | header | sort header | Ontology Class Path | sort | — | — |
| CM-05.E14 | header | sort header | Ontology Property Path | sort | — | — |
| CM-05.E15 | row | text button | XQuery | only when the rule has an XPath condition; opens the "XPath Condition" dialog (read-only, highlighted) | — | `img/CM-05-xpath-condition.png` |
| CM-05.E16 | row | icon button (…) "Actions" | — | row menu | — | `img/CM-05-row-actions.png` |
| CM-05.E17 | row menu | menu item `#edit_button` | Edit | opens the drawer in edit mode, prefilled | — | `img/CM-05-edit-drawer.png` |
| CM-05.E18 | row menu | menu item `#delete_button` | Delete | opens "Delete It?" | — | `img/CM-05-delete-confirm.png` |
| CM-05.E19 | confirm | button | No | close | — | — |
| CM-05.E20 | confirm | button | Yes | delete, then reload the list | DELETE `/conceptual_mapping_rules/{id}`; GET `/conceptual_mapping_rules` | `img/CM-05-deleted.png` |
| CM-05.E21 | pagination | select | rows per page | 5/10/25/50/All, client-side | — | — |
| CM-05.E22 | pagination | buttons | first/prev/pages/next/last | client-side | — | — |
| CM-05.E23 | drawer | autocomplete (required `*`) | Structural Element | type to filter the 1563 SDK ids; Yup `required('Structural Element is required')` (+ HTML required bubble) | — (loaded with the page) | `img/CM-05-add-empty-save.png` |
| CM-05.E24 | drawer | checkbox | Use Ontology Fragment Editor | on by default when creating, off when editing; when on, E27/E28 are disabled and computed from E25 | — | — |
| CM-05.E25 | drawer | autocomplete | Class → Property → Class or Data Type → … | step picker over the project's ontology terms (319 classes, 697 properties): first a class, then a property, then a class or datatype, and so on; disabled after a datatype ("Complete") | GET `/ontology/terms` (on page load, all) | `img/CM-05-fragment-editor.png` |
| CM-05.E26 | drawer | chips with × | `CLASS - epo:…`, `PROPERTY - …` | the picked chain; × removes that step and all after it | — | — |
| CM-05.E27 | drawer | text (required) | Ontology Class Path | Yup `required('Class Path is required')`; computed as the classes/datatypes joined by ` / ` when E24 is on | — | — |
| CM-05.E28 | drawer | text (required) | Ontology Property Path | Yup `required('Property Path is required')`; computed as `?this <p1> / <p2> ?value` (or `?this a <class>` when only a class is picked) | — | — |
| CM-05.E29 | drawer | text | XPath Condition | single-line text | — | — |
| CM-05.E30 | drawer | text | Min XSD Version | free text | — | — |
| CM-05.E31 | drawer | text | Max XSD Version | free text | — | — |
| CM-05.E32 | drawer | checkboxes | All Packages; one per package | → `refers_to_mapping_package_ids` | GET `/mapping_packages` | — |
| CM-05.E33 | drawer | submit | Save | create or update; toast "Added successfully" / "Updated successfully"; closes and reloads the list | POST `/conceptual_mapping_rules` or PATCH `/conceptual_mapping_rules/{id}` | CM-05 |

The drawer has no fields for status, triple map, SPARQL assertions or notes; those are set in
CM-02/03, CM-01 cell dialogs or CM-06.

API calls on load: `GET /conceptual_mapping_rules` (all rules), `GET /fields_registry/elements`
(all), `GET /ontology/terms` (all), shell calls; all 200.

Check: 89 interactive nodes = 61 page + 28 shell.

Detail (phase 3): 89 interactive nodes: 61 page nodes, all matched (E01–E03; E04, E05; E07; table
scroll region; E08–E14; 11 × E15; 25 × E16; 11 × E21/E22) and 28 shell nodes. Drawer and dialog
elements are in the state captures.

## States

| State | Image | Notes |
|---|---|---|
| default | `img/CM-05.png` | all 1226 rules, 25 per page. |
| search | `img/CM-05-search.png` | `BT-01(c)-Procedure-Scheme` → the two ZZ capture rules. |
| XPath condition dialog | `img/CM-05-xpath-condition.png` | rule 1: the notice-subtype condition. |
| add drawer | `img/CM-05-add-drawer.png` | "Create Item"; editor on. |
| add, Save with nothing filled | `img/CM-05-add-empty-save.png` | browser bubble on Structural Element; the Yup messages appear under the fields once touched. |
| fragment editor in use | `img/CM-05-fragment-editor.png` | after picking a class, the picker asks for a Property; typing "legal" lists `epo-not:hasLegalBasis`, … |
| row menu | `img/CM-05-row-actions.png` | Edit, Delete. |
| edit drawer | `img/CM-05-edit-drawer.png` | "Edit Item" on the ZZ rule; editor off, paths editable. |
| delete confirmation | `img/CM-05-delete-confirm.png` | "Delete It?" No / Yes. |
| after delete | `img/CM-05-deleted.png` | ZZ capture rule removed; list reloaded. |
| empty | — | not reachable with this data. |

## Observations

- The tab says "In development" but the list is not filtered by status: it shows all 1226 rules
  (FIND-126). It differs from the Overview only in columns and in the editing drawer.
- Rules created in the UI have no `sort_order` and appear first (the ZZ rules in
  `img/CM-05-delete-confirm.png`) (FIND-129).
- The drawer's Save validates both paths as required, the long form (CM-02) does not: the same rule
  can be valid in one form and invalid in the other.
- `add-edit-drawer.js:113–125` (`handleAutocompleteChange`) is passed to the editor as `onSelect`
  but the editor never calls it; the paths are built by the effect at `:101` instead. The two code
  paths use different type casing (`property` vs `PROPERTY`). Dead code, no visible effect.
- Delete here asks for confirmation; it deletes even if the rule is in a package or linked to SPARQL
  assertions, without saying so.
