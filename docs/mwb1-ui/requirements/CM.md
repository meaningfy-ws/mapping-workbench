# Requirements: CM (conceptual mapping rules)

Derived from the CM screens as built (`6cb1672c`). Each states what the system shall let a user do,
traced to element ids and code. Frontend paths are relative to `mapping_workbench/frontend/src/`,
backend paths to `mapping_workbench/backend/`, all `@6cb1672c`. Defects found while tracing are in
[findings.md](../findings.md) (FIND-115..133), not here.

## Rule model

| id | requirement | trace |
|---|---|---|
| REQ-CM-001 | A CM rule shall map exactly one source structural element (field or node of the project's fields registry) to a target ontology fragment given as a class path and a property path. | CM-02.E05–E07, CM-05.E23/E27/E28; `conceptual_mapping_rule/models/entity.py:87` |
| REQ-CM-002 | A rule shall be able to carry an XPath condition restricting where it applies, and a min/max eForms SDK version range. | CM-02.E02/E03/E08, CM-05.E29–E31; `entity.py:88–92` |
| REQ-CM-003 | A rule shall be able to reference one generic RML triple map fragment, any number of mapping packages and any number of SPARQL assertion queries. | CM-01.E16–E19/E30–E38, CM-02.E09–E12; `entity.py:95–96`, `core/models/base_mapping_package_resource_entity.py:19` |
| REQ-CM-004 | A rule shall carry three separate note lists — mapping, editorial, feedback — each note having text, optional title and priority (high, normal, low), author and time. | CM-02.E13–E21, CM-03.E13–E21, CM-06.E08–E14; `entity.py:37`, `:48`, `:98–100` |
| REQ-CM-005 | A rule shall carry a review status from a fixed list of 12 values, defaulting to "Under development". | CM-06.E07; `entity.py:68`, `:165` |
| REQ-CM-006 | A rule shall keep its position in the source CM table (`sort_order`), used to order lists and name generated assertions. | CM-01.E13; `entity.py:189`; `package_validator/services/sparql_cm_assertions.py:280` |
| REQ-CM-007 | On every save the system shall check each prefixed term of the class and property paths against the project's ontology terms and record per-term and overall validity. | CM-02.E05/E06/E22, CM-03.E22; `conceptual_mapping_rule/services/api.py:121–152`; POST `/ontology/check_content_terms_validity` |

## List and find

| id | requirement | trace |
|---|---|---|
| REQ-CM-010 | A user shall be able to list all rules of the session project with source element, SDK range, class path, property path, triple map presence, packages, SPARQL assertions and note count, 25 per page (5/10/25/50/all). | CM-01 table, CM-01.E24/E25; `sections/app/conceptual-mapping-rule/list-table.js:1001` |
| REQ-CM-011 | A user shall be able to search rules by source element id, XPath, condition, versions and paths. | CM-01.E05, CM-05.E05; `pages/app/conceptual-mapping-rules/overview/index.js:50`, `develop/index.js:23` |
| REQ-CM-012 | A user shall be able to filter rules by term validity (valid / invalid). (Built but not working — FIND-115.) | CM-01.E07/E08; `overview/index.js:41`; backend filter `terms_validity` in `entrypoints/api/routes.py:66` |
| REQ-CM-013 | A user shall be able to sort rules by CM order, and in the editor by any of field id, absolute XPath, XPath condition, min/max version, class path, property path. | CM-01.E13, CM-05.E08–E14 |
| REQ-CM-014 | A user shall be able to see, per path, which terms are known and which are unknown, and to switch between this detailed view and a compact view. | CM-01.E12/E14, CM-02.E05/E06; `list-table.js:664–697`, `edit-form.js:155` |
| REQ-CM-015 | A user shall be able to expand a rule to see its source element id, name and absolute XPath and its target paths. | CM-01.E14; `list-table.js:825` |
| REQ-CM-016 | A user shall be able to read all notes of a rule from the list. | CM-01.E20; `list-table.js:1070` |

## Author

| id | requirement | trace |
|---|---|---|
| REQ-CM-020 | A user shall be able to create a rule with all its attributes in one form; only the structural element is mandatory. | CM-02; `edit-form.js:222`; POST `/conceptual_mapping_rules` (API-CONCEPTUAL-MAPPING-RULES-02) |
| REQ-CM-021 | A user shall be able to create or edit a rule in a quick drawer next to the rule table, where structural element, class path and property path are mandatory. | CM-05.E07/E17/E23–E33; `develop/add-edit-drawer.js:74` |
| REQ-CM-022 | A user shall be able to compose the target paths by picking ontology terms in sequence (class, property, class or datatype, …), the system writing the class path and the `?this … ?value` property path. | CM-05.E24–E28; `develop/ontology_fragment_editor.js:18`, `add-edit-drawer.js:101` |
| REQ-CM-023 | While typing a path, the system shall suggest prefixed ontology terms matching the last word (≥ 3 characters). | CM-02.E05/E06; `edit-form.js:313`; GET `/ontology/prefixed_terms` |
| REQ-CM-024 | A user shall be able to edit any attribute of an existing rule, and delete notes from it. | CM-03; `edit-form.js:250`, `:304`; PATCH `/conceptual_mapping_rules/{id}` (API-CONCEPTUAL-MAPPING-RULES-03) |
| REQ-CM-025 | A user shall be able to clone a rule into a new rule and continue editing the copy. | CM-03.E23; `edit-form.js:290`; POST `/conceptual_mapping_rules/{id}/clone` |
| REQ-CM-026 | A user shall be able to delete a rule after confirming; its derived CM group is deleted with it. | CM-01.E23/E40, CM-05.E18/E20; `services/api.py:116` |
| REQ-CM-027 | A user shall be able to change a rule's triple map fragment, packages and SPARQL assertions directly from the list, and optionally edit the fragment's RML content there. | CM-01.E16/E18/E19/E30–E38; `list-table.js:142`, `:397`, `:507` |
| REQ-CM-028 | A user shall be able to view a rule read-only. (Built as an empty page — FIND-121.) | CM-04; `pages/app/conceptual-mapping-rules/[id]/view.js` |

## Review

| id | requirement | trace |
|---|---|---|
| REQ-CM-030 | A reviewer shall be able to browse rules as cards, optionally narrowed to one structural element, each showing SDK range, parent element, absolute XPath, condition and ontology fragment. | CM-06.E04, cards; `review/index.js:95`, `cm-card.js:137` |
| REQ-CM-031 | A reviewer shall be able to set a rule's review status, saved immediately. | CM-06.E07; `cm-card.js:47`; GET `/conceptual_mapping_rules/status/list` |
| REQ-CM-032 | A reviewer shall be able to read and add editorial, feedback and mapping notes of a rule, each new note recording its author. | CM-06.E08–E14; `cm-notes.js:47`; `entrypoints/api/routes.py:196` |
| REQ-CM-033 | A reviewer shall be able to read the SPARQL assertion queries linked to a rule. | CM-06.E11; `cm-query.js:14` |

## Generate

| id | requirement | trace |
|---|---|---|
| REQ-CM-040 | A user shall be able to generate SHACL shapes from the rules, for one package's resources or for all project resources, closed or open, as a background task. | CM-01.E09/E27–E29; `overview/index.js:61`; `entrypoints/api/routes.py:383` |
| REQ-CM-041 | A user shall be able to generate one SPARQL ASK assertion query per rule into the project's `cm_assertions` suite, as a background task, optionally clearing the suite first. (The clearing always happens — FIND-124.) | CM-08.E03/E04; `tasks/services/tasks.py:25`; `package_validator/services/sparql_cm_assertions.py:143` |
| REQ-CM-042 | A user shall be able to see the conceptual mapping groups derived from the rules (group name, instance type, iterator XPath, SDK range). (Unreachable and empty — FIND-125.) | CM-07; `conceptual_mapping_group/models/conceptual_mapping_group.py:33` |

## Business rules and dependencies

| id | rule | trace |
|---|---|---|
| REQ-CM-050 | Every CM list and form is scoped to the session project; rules, elements, fragments, packages, terms and SPARQL resources come from that project only. | `mapping_workbench/frontend/src/api/conceptual-mapping-rules/index.js:32` (`isProjectResource`), `api/section/index.js:61` |
| REQ-CM-051 | Creating rules requires the project's fields registry (structural elements); term checking and the fragment editor require the project's ontology terms; the RML and SPARQL links require generic triple map fragments and CM-assertion SPARQL resources. | CM-02 load calls; CM-05 load calls |
| REQ-CM-052 | Rules belong to mapping packages through `refers_to_mapping_package_ids`; a new rule can be put in the default package. | CM-02.E10/E11 (`withDefaultPackage`), CM-05.E32 |

## Elements not covered by a requirement (cosmetic or navigation)

CM-01.E01–E03, CM-05.E01–E03, CM-06.E01–E03 (tabs), back links CM-02.E01, CM-03.E01, CM-04.E01,
breadcrumbs CM-07.E01, CM-08.E01/E02, Cancel buttons CM-02.E24 and CM-03.E24, dialog No buttons,
CM-07.E02–E10 (prototype), CM-02.E23 (Clone on create, defect).
