# CM-03 Edit conceptual mapping rule

| | |
|---|---|
| Route | `/app/conceptual-mapping-rules/[id]/edit` (id = rule ObjectId; shown with rule 6 `6b140b8eeb687b428af7d9e9`) |
| Reached from | CM-01.E22 (row menu Edit); CM-03.E24 Clone (opens the clone); direct URL |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/conceptual-mapping-rules/[id]/edit.js:20@6cb1672c`, form `sections/app/conceptual-mapping-rule/edit-form.js:101@6cb1672c` (same form as CM-02), clone `edit-form.js:290`, note delete `edit-form.js:304` |
| Images | `img/CM-03.png` (full page) and the states below |
| Capture | `captures/CM-03.json` |

![CM-03](../../img/CM-03.png)

## Purpose

Change every attribute of one rule, read and prune its notes, add one note of each kind, or clone
the rule into a new one.

## Regions

As CM-02, plus a header with the rule id chip above the form. The heading text above the chip is
empty (FIND-122). With a notes switch on, each existing note is shown as a coloured card (red high,
green normal, blue low) with a Delete button.

## Active elements

The fields behave as in CM-02 (same component); only the differences are described.

| id | region | kind | label | does / validation | API call | leads to |
|---|---|---|---|---|---|---|
| CM-03.E01 | back link | link | ← Conceptual Mapping Rules | navigate | — | CM-01 |
| CM-03.E02 | rule card | text | Min XSD Version | as CM-02.E02, prefilled | — | — |
| CM-03.E03 | rule card | text | Max XSD Version | as CM-02.E03 | — | — |
| CM-03.E04 | rule card | text | Status | as CM-02.E04; imported rules show it empty | — | — |
| CM-03.E05 | rule card | autocomplete | Target Class Path | as CM-02.E05; the term check runs on load, so the validity lines are visible at once | POST `/ontology/check_content_terms_validity` | — |
| CM-03.E06 | rule card | autocomplete | Target Property Path | as CM-02.E06 | as E05 | — |
| CM-03.E07 | source card | select (required) | Structural Element | as CM-02.E07, prefilled | GET `/fields_registry/elements` | — |
| CM-03.E08 | source card | code area | XPath Condition | as CM-02.E08 | — | — |
| CM-03.E09 | RML card | select | Triple Map Fragment | as CM-02.E09 | GET `/generic_triple_map_fragments` | — |
| CM-03.E10 | packages card | checkbox | All Packages | as CM-02.E10 | GET `/mapping_packages` | — |
| CM-03.E11 | packages card | checkbox per package | (package title) | as CM-02.E11 | — | — |
| CM-03.E12 | SPARQL card | multi-select | SPARQL Test File Resources | as CM-02.E12 | GET `/sparql_test_suites/project/file_resources?type=cm_assertion` | — |
| CM-03.E13 | mapping notes | switch | Mapping Notes (n) | shows the existing mapping notes | — | `img/CM-03-notes-shown.png` |
| CM-03.E14 | mapping notes | button (per note) | Delete | removes the note from the form; saved on Update | — | — |
| CM-03.E15 | mapping notes | radios | Priority | as CM-02.E14 | — | — |
| CM-03.E16 | mapping notes | textarea | Add new Mapping Note … | as CM-02.E15 | — | — |
| CM-03.E17 | editorial notes | switch | Editorial Notes (n) | as E13 | — | — |
| CM-03.E18 | editorial notes | button (per note) | Delete | as E14 | — | — |
| CM-03.E19 | editorial notes | radios | Priority | — | — | — |
| CM-03.E20 | editorial notes | textarea | Add new Editorial Note … | — | — | — |
| CM-03.E21 | feedback notes | switch / Delete / radios / textarea | Feedback Notes (n) | as E13–E16 | — | — |
| CM-03.E22 | actions | submit | Update | saves all fields; the server re-checks the terms and stores `terms_validity`; toast "Conceptual Mapping Rule Updated"; stays on the page | PATCH `/conceptual_mapping_rules/{id}` (API-CONCEPTUAL-MAPPING-RULES-03) | CM-03 — `img/CM-03-updated.png` |
| CM-03.E23 | actions | button | Clone | copies the rule (all fields, notes included) and opens the copy's edit page; toast "Rule successfully cloned." | POST `/conceptual_mapping_rules/{id}/clone` (API-CONCEPTUAL-MAPPING-RULES-06) | CM-03 of the clone — `img/CM-03-cloned.png` |
| CM-03.E24 | actions | link button | Cancel | navigate, nothing saved | — | CM-01 |

API calls on load: `GET /conceptual_mapping_rules/{id}`, the five selector lists of CM-02, two
`POST /ontology/check_content_terms_validity`; all 200.

Check: 63 interactive nodes = 35 page + 28 shell.

Detail (phase 3): 63 interactive nodes: 35 page nodes, all matched (E01–E13, E15–E17, E19–E24 with
the select/hidden-input pairs of CM-02; per-note Delete buttons appear only with a switch on) and
28 shell nodes.

## States

| State | Image | Notes |
|---|---|---|
| default (imported rule 6) | `img/CM-03.png` | at capture time the class/property path term `epo-not:PreMarketConsultationNotice` was reported unknown. |
| notes shown | `img/CM-03-notes-shown.png` | ZZ rule: Mapping Notes switch on (one note with Delete); a new editorial note typed with High priority. |
| updated | `img/CM-03-updated.png` | ZZ rule after Update (max SDK 1.14 and the editorial note saved); toast. |
| cloned | `img/CM-03-cloned.png` | the clone's edit page (new id in the URL). |
| not found / bad id | — | not captured: the page renders nothing until the item loads (`edit.js:35`). |

## Observations

- The page heading uses `item.field_title ?? item.field_id`, fields a CM rule does not have, so only
  the id chip is shown (FIND-122).
- Hooks are called after early returns (`edit.js:22–33`): React logs "change in the order of Hooks"
  (FIND-123).
- The "loading" guard of the form never fires (`edit-form.js:134`, `:331`: `e => e++` never
  increments and the test is inverted), so the form renders before its selectors are loaded and MUI
  warns "out-of-range value … for the select component" (FIND-131).
- A note added here is stored with `title: ""` and without `created_at`/`created_by`
  (FIND-119). Deleting a note only edits the form array; nothing records who removed it.
- Update saves the whole form, including `refers_to_mapping_package_ids` and `sparql_assertions`, so
  concurrent edits from the CM-01 cell dialogs are overwritten without warning.
- The clone keeps the original's notes, packages and `created_at` and gets no `sort_order`.
