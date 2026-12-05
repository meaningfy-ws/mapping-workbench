# CM-02 Create conceptual mapping rule

| | |
|---|---|
| Route | `/app/conceptual-mapping-rules/overview/create` |
| Reached from | CM-01.E10 "Add" |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/conceptual-mapping-rules/overview/create.js:17@6cb1672c`, form `sections/app/conceptual-mapping-rule/edit-form.js:101@6cb1672c` (shared with CM-03), term check `edit-form.js:155`, submit `edit-form.js:227` |
| Images | `img/CM-02.png` (full page) and the states below |
| Capture | `captures/CM-02.json` |

![CM-02](../../img/CM-02.png)

## Purpose

Create one CM rule with every attribute at once: the source element, the SDK version range, the
target class and property paths (with live checking of the ontology terms), the RML triple map,
packages, SPARQL assertions and first notes. It is the long form; CM-05 offers a short drawer for
the same job.

## Regions

1. **Back link** to the rule list.
2. **Create Conceptual Mapping Rule** card: Min XSD Version, Max XSD Version, Status, Target Class Path, Target Property Path (with term-validity results below each path).
3. **Source Structural Element** card: Structural Element (required), XPath Condition.
4. **RML Triple Map** card: Triple Map Fragment.
5. **Mapping Packages** card: All Packages + one checkbox per package.
6. **SPARQL Assertions** card: SPARQL Test File Resources selector.
7. **Mapping Notes / Editorial Notes / Feedback Notes** cards: show-existing switch, priority radios, new-note text.
8. **Actions** card: Create, Clone, Cancel.

## Active elements

| id | region | kind | label | does / validation | API call | leads to |
|---|---|---|---|---|---|---|
| CM-02.E01 | back link | link | ← Conceptual Mapping Rules | navigate | — | CM-01 |
| CM-02.E02 | rule card | text | Min XSD Version | free text → `min_sdk_version`; no validation | — | — |
| CM-02.E03 | rule card | text | Max XSD Version | free text → `max_sdk_version`; no validation | — | — |
| CM-02.E04 | rule card | text | Status | free text → `status` (FIND-127: CM-06 offers 12 fixed values) | — | — |
| CM-02.E05 | rule card | autocomplete (free text) | Target Class Path | suggestions from the project's prefixed terms once the last word has ≥ 3 characters (`edit-form.js:313`); choosing one replaces the last word. On blur: checks the terms, shows the path with each term green/red and one line per term "… is a known / an unknown term"; toast "Terms checked for validity." No required check | GET `/ontology/prefixed_terms` (on load); POST `/ontology/check_content_terms_validity` (on blur) | `img/CM-02-filled.png` |
| CM-02.E06 | rule card | autocomplete (free text) | Target Property Path | as E05, for `target_property_path` | as E05 | — |
| CM-02.E07 | source card | select (required `*`) | Structural Element | one of the 1563 fields/nodes, labelled by SDK id, sorted; Yup `required('Structural Element is required')` and HTML `required` — only the browser bubble "Please fill out this field." shows | GET `/fields_registry/elements` (all, API-FIELDS-REGISTRY-01) | `img/CM-02-empty-submit.png` |
| CM-02.E08 | source card | code area (XQuery highlighting) | XPath Condition | free text → `xpath_condition` | — | — |
| CM-02.E09 | RML card | select | Triple Map Fragment | one of 86 generic fragments by URI, or empty | GET `/generic_triple_map_fragments` | — |
| CM-02.E10 | packages card | checkbox | All Packages | ticks/unticks all packages | GET `/mapping_packages` | — |
| CM-02.E11 | packages card | checkbox (one per package) | Package eForms all subtypes, SDK v1.13, ePO 4.0.0 | → `refers_to_mapping_package_ids` | — | — |
| CM-02.E12 | SPARQL card | multi-select | SPARQL Test File Resources | link CM-assertion queries → `sparql_assertions` | GET `/sparql_test_suites/project/file_resources?type=cm_assertion` | — |
| CM-02.E13 | mapping notes | switch | Mapping Notes (n) | shows the rule's existing mapping notes (none on create) | — | — |
| CM-02.E14 | mapping notes | radios | Priority: High / Normal / Low | priority of the new note (default Normal) | — | — |
| CM-02.E15 | mapping notes | textarea | Add new Mapping Note … (helper "… public") | text of a new mapping note, added on submit if not empty; no title field | — | — |
| CM-02.E16 | editorial notes | switch | Editorial Notes (n) | as E13 | — | — |
| CM-02.E17 | editorial notes | radios | Priority | as E14 | — | — |
| CM-02.E18 | editorial notes | textarea | Add new Editorial Note … (helper "… private") | as E15 | — | — |
| CM-02.E19 | feedback notes | switch | Feedback Notes (n) | as E13 | — | — |
| CM-02.E20 | feedback notes | radios | Priority | as E14 | — | — |
| CM-02.E21 | feedback notes | textarea | Add new Feedback Note … (helper "… private") | as E15 | — | — |
| CM-02.E22 | actions | submit button | Create | validates (E07 only), creates the rule; the server checks the terms and stores `terms_validity`; toast "Conceptual Mapping Rule Created" | POST `/conceptual_mapping_rules` (API-CONCEPTUAL-MAPPING-RULES-02), 201 | CM-01 (`edit-form.js:259`) — `img/CM-02-created.png` |
| CM-02.E23 | actions | button | Clone | shown on the create form too: clones rule `undefined` → 422, toast "Request failed with status code 422" (FIND-120) | POST `/conceptual_mapping_rules/undefined/clone` | `img/CM-02-clone-on-create.png` |
| CM-02.E24 | actions | link button | Cancel | navigate, nothing saved | — | CM-01 |

API calls on load: `GET /fields_registry/elements`, `/generic_triple_map_fragments`,
`/mapping_packages`, `/ontology/prefixed_terms`, `/sparql_test_suites/project/file_resources`, and
two `POST /ontology/check_content_terms_validity` with empty content; all 200.

Check: 63 interactive nodes = 35 page + 28 shell.

Detail (phase 3): 63 interactive nodes: 35 page nodes, all matched (E01; E02–E04; E05, E06; E07 as
select + hidden input; E08; E09 as select + input; E10, E11 as menu item + checkbox each; E12 as
select + input; 3 × 3 radios; 3 textareas; 3 switches E13/E16/E19; E22–E24) and 28 shell nodes.

## States

| State | Image | Notes |
|---|---|---|
| default | `img/CM-02.png` | empty form; packages unticked; Normal priority preselected. |
| submit with nothing filled | `img/CM-02-empty-submit.png` | the browser scrolls to the hidden Structural Element input and shows "Please fill out this field." behind the stepper; no inline error text. |
| Clone on create | `img/CM-02-clone-on-create.png` | 422 toast (FIND-120). |
| filled | `img/CM-02-filled.png` | the ZZ capture rule: `BT-01(c)-Procedure-Scheme`, 1.13, "Under development", class path all known (green), property path with unknown `adms:schemeAgency` (red). |
| created | `img/CM-02-created.png` | redirected to CM-01, which is still loading (skeleton + "Create Conceptual Rule" button); toasts. |

## Observations

- Only the structural element is mandatory. Empty class and property paths, unknown terms, an
  unparsable property path or an inverted version range are all accepted (the CM-05 drawer, in
  contrast, requires both paths).
- The mapping group cannot be set (the field is commented out, `edit-form.js:205`); the server does
  not create one either (`services/api.py:66`, FIXME).
- Notes typed here are saved without author and date (`edit-form.js:194`, `:231`), which later breaks
  the CM-06 notes dialogs (FIND-119, FIND-118).
- "… public" under mapping notes and "… private" under editorial and feedback notes suggests a
  visibility rule that the model and API do not have (FIND-132).
- The new rule has no `sort_order` (FIND-129).
