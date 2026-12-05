# CM-06 Conceptual mapping rules: in review

| | |
|---|---|
| Route | `/app/conceptual-mapping-rules/review` |
| Reached from | CM tab "In review" (CM-01.E03, CM-05.E03); HOME-01.E10 "Review" |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/conceptual-mapping-rules/review/index.js:58@6cb1672c`, card `sections/app/conceptual-mapping-rule/cm-card.js:26@6cb1672c`, notes `sections/app/conceptual-mapping-rule/cm-notes.js:47@6cb1672c`, query `sections/app/conceptual-mapping-rule/cm-query.js:14@6cb1672c` |
| Images | `img/CM-06.png` (full page, 25 cards), `img/CM-06-top.png` (viewport) and the states below |
| Capture | `captures/CM-06.json` |

![CM-06](../../img/CM-06-top.png)

## Purpose

The reviewer's screen: rules shown one card each, optionally narrowed to one structural element,
where the reviewer sets the review **status** of each rule and reads and adds **editorial**,
**feedback** and **mapping** notes, and reads the SPARQL assertions linked to the rule.

## Regions

1. Shell; CM tabs (In review selected).
2. Structural Element picker and pagination (25 cards per page by default).
3. One card per rule: left — Min/Max version, Parent ID, XPath Expression (absolute XPath),
   XPath Condition (if any), Ontology Fragment (class path and property path), one "Query" button per
   linked SPARQL assertion; right — Status select and three notes buttons.
4. Dialogs: notes (per type), SPARQL query.

## Active elements

| id | region | kind | label | does / validation | API call | leads to |
|---|---|---|---|---|---|---|
| CM-06.E01 | tabs | tab | Overview | navigate | — | CM-01 |
| CM-06.E02 | tabs | tab | In development | navigate | — | CM-05 |
| CM-06.E03 | tabs | tab | In review | current | — | CM-06 |
| CM-06.E04 | picker | autocomplete (+ open, clear) | Structural Element | type an SDK id; selecting one reloads only that element's rules; clearing reloads all | GET `/conceptual_mapping_rules?source_structural_elements=<id>` (API-CONCEPTUAL-MAPPING-RULES-01); GET `/fields_registry/elements/{id}` | `img/CM-06-filtered.png` |
| CM-06.E05 | pagination | select | Rows per page | 5/10/25/50/All, client-side | — | `img/CM-06-rows-per-page.png` |
| CM-06.E06 | pagination | buttons | first, previous, next, last | client-side ("1–25 of 1226") | — | — |
| CM-06.E07 | card | select | Status | 12 values from the server; changing it **saves at once** (no confirm); toast "Status updated" | GET `/conceptual_mapping_rules/status/list` (on load, API-CONCEPTUAL-MAPPING-RULES-14); PATCH `/conceptual_mapping_rules/{id}` `{status, source_structural_element}` | `img/CM-06-status-menu.png`, `img/CM-06-status-changed.png` |
| CM-06.E08 | card | text button | Editorial Notes | opens the notes dialog for `editorial_notes` | GET `/conceptual_mapping_rules/{id}/editorial_notes?project_id=…` (API-…-08) | `img/CM-06-editorial-notes.png` (500) |
| CM-06.E09 | card | text button | Feedback Notes | as E08 for `feedback_notes` | GET `…/feedback_notes` (API-…-10) | `img/CM-06-feedback-notes.png` |
| CM-06.E10 | card | text button | Mappings Notes | as E08 for `mapping_notes` | GET `…/mapping_notes` (API-…-12) | `img/CM-06-mapping-notes-error.png` (500) |
| CM-06.E11 | card | text button (one per linked assertion) | Query | opens a dialog with the SPARQL query, title as heading | GET `/sparql_test_suites/file_resources/{id}` (on card load) | — (no rule has assertions in this data) |
| CM-06.E12 | notes dialog | list | (notes) | read-only; each note: text and "by <email>"; title and priority are not returned, so all show green | — | — |
| CM-06.E13 | notes dialog | textarea | Add new Note … | Yup `required('Comment is required!')` (no error text rendered; the submit is just ignored) | — | — |
| CM-06.E14 | notes dialog | submit | Add | appends a note with the current user as author, then reloads the list; toast "Note added" | POST `/conceptual_mapping_rules/{id}/<type>_notes?project_id=…` (API-…-09/11/13) | `img/CM-06-feedback-note-added.png` |

API calls on load: `GET /conceptual_mapping_rules` (all), `GET /conceptual_mapping_rules/status/list`,
`GET /fields_registry/elements` (all, for the picker), then one
`GET /fields_registry/elements/{id}` per card on the page (25 calls, often the same id) to show the
Parent ID and XPath; 31 calls, all 200. The console fills with 75 MUI warnings
("out-of-range value `null` for the select (name="status")" for every card of an imported rule).

Check: 164 interactive nodes = 136 page + 28 shell.

Detail (phase 3): 164 interactive nodes: 136 page nodes, all matched (E01–E03; E04 input + open
button; E05 select + input; 4 × E06; 25 cards × (E07 select + its input, E08, E09, E10)) and 28 shell
nodes.

## States

| State | Image | Notes |
|---|---|---|
| default | `img/CM-06.png`, `img/CM-06-top.png` | 25 cards; Status empty on all imported rules. |
| filtered by element | `img/CM-06-filtered.png` | `BT-01(c)-Procedure-Scheme`: the ZZ rule and its clone. |
| rows per page menu | `img/CM-06-rows-per-page.png` | |
| status menu | `img/CM-06-status-menu.png` | the 12 statuses. |
| status changed | `img/CM-06-status-changed.png` | ZZ rule → "For internal review"; toast. |
| feedback notes dialog | `img/CM-06-feedback-notes.png` | empty list, new note typed. |
| note added | `img/CM-06-feedback-note-added.png` | "ZZ capture feedback note — by admin@example.com". |
| editorial notes, error | `img/CM-06-editorial-notes.png` | the ZZ rule's editorial note was added in CM-03 (no author) → 500 → Next.js "Unhandled Runtime Error" overlay (FIND-118). |
| mapping notes, error | `img/CM-06-mapping-notes-error.png` | same 500 for the mapping note added in CM-02. The same happens for every imported rule with a mapping note (490 rules), checked with `GET /conceptual_mapping_rules/6b140b8eeb687b428af7d9e9/mapping_notes` → 500 `'NoneType' object has no attribute 'fetch'`. |

## Observations

- "In review" is not a filter: all rules are listed whatever their status (FIND-126). There is no
  filter by status, author or package, and no way to see which rules changed status.
- The notes dialogs only work for notes added in this dialog. Notes from the import or from the
  CM-02/03 form have no `created_by`, and the backend dereferences it unconditionally
  (`conceptual_mapping_rule/services/data.py:89`, `:106`, `:123`) → HTTP 500 and a runtime error
  overlay in the dev build (FIND-118). The response model `ConceptualMappingRuleCommentOut`
  (`models/entity.py:59`) drops `title` and `priority` (FIND-119).
- The status is the only workflow control in the application and it has no transitions: any status
  can be set from any other, by any user, without a note.
- The card fetches its structural element again even when the picker already loaded it (per-card
  `useEffect`, `cm-card.js:37`).
- "Mappings Notes" (plural "Mappings") is a label slip.
