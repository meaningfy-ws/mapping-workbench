# Requirements: FN

These requirements come from what screens FN-01 … FN-08 do as built. Each one cites the elements and the code it comes from.
Model: `mapping_workbench/backend/fields_registry/models/field_registry.py@6cb1672c`.

| id | requirement | trace |
|---|---|---|
| REQ-FN-001 | Each project shall hold a registry of structural elements. A structural element is either a **node** (a non-leaf XPath, id `ND-*`) or a **field** (a leaf XPath, id `BT-*`/`OPP-*`/`OPT-*`). Each one has an SDK element id, an optional name, a parent node id, an absolute XPath, a relative XPath, a repeatable flag, a business-term id and description, and the SDK versions it appears in. | FN-01.E19, FN-04.E02; `field_registry.py:90@6cb1672c` |
| REQ-FN-002 | A structural element's identity shall be derived from its content (a hash), so that the same element imported twice is stored once. | `mapping_workbench/backend/fields_registry/models/field_registry.py:216@6cb1672c` |
| REQ-FN-003 | The user shall list all structural elements of the project with id/name, parent node and type. The list can be searched by id and absolute XPath, filtered by type (node / field), sorted by element, parent and type, and paged. | FN-01.E02–E18; `overview/index.js:32@6cb1672c` |
| REQ-FN-004 | The user shall expand a list row to read the absolute and relative XPath, the repeatable flag and the versions without leaving the list. | FN-01.E19; `list-table.js@6cb1672c` |
| REQ-FN-005 | The user shall create a structural element by entering an SDK element id, an absolute XPath, a relative XPath and a parent node id. The id and the absolute XPath are required. | FN-02.E02–E06; `fields-and-nodes/edit-form.js:81@6cb1672c` |
| REQ-FN-006 | The user shall edit those same four attributes of an existing element. | FN-03.E02–E06; `edit-form.js:81@6cb1672c` |
| REQ-FN-007 | The user shall view an element's details read only. | FN-04.E02; `basic-details.js:49@6cb1672c` |
| REQ-FN-008 | The user shall delete an element after a confirmation. Deleting it removes the element from the conceptual mapping rules that use it as their source. | FN-01.E20–E23; `fields_registry/services/api.py:115@6cb1672c` |
| REQ-FN-009 | The user shall import the structural elements of one or more eForms SDK versions into the project. Versions already in the application's SDK pool are copied from there. A version that is not in the pool is downloaded from a GitHub repository URL the user gives. | FN-05.E02–E04; `fields_registry/entrypoints/api/routes.py@6cb1672c`, `import_fields_registry.py@6cb1672c` |
| REQ-FN-010 | Before an import, the system shall check the requested versions and report duplicates, badly formatted versions, versions not in the pool, and a missing or invalid repository URL. It shall not start the import while any of these errors remain. | FN-05 validation-errors; `import.js:60@6cb1672c` |
| REQ-FN-011 | The import shall run as a background task. | FN-05.E04; `routes.py@6cb1672c` (`tasks/import_eforms_xsd`) |
| REQ-FN-012 | The user shall define an element from a sample XML file: choose a test data file, click a tag or attribute in the rendered XML to get its absolute XPath, and look up the candidate parent nodes for that XPath. | FN-06.E02–E10; `develop/index.js@6cb1672c`, `file.js:36@6cb1672c` |
| REQ-FN-013 | The user shall save an element defined from a sample file with an id, a label, an absolute XPath and a type. Saving an id that already exists replaces the stored element. | FN-06.E11–E14; `services/api.py:131@6cb1672c` |
| REQ-FN-014 | The user shall browse the structural elements as a tree of nodes and fields that follows the parent node links. | FN-08.E02–E04; `tree-view/tree-view.js@6cb1672c` |
| REQ-FN-015 | The Overview, Tree View and Define pages shall be reachable from one another as tabs of the Elements Definition stage. | FN-01.E01, FN-06.E01, FN-08.E01; `elements-definition/index.js:23@6cb1672c` |

Not derived from the build, because the build contradicts itself or does not show it:
- The absolute XPath limit of 255 characters (FN-06 form) conflicts with the imported data, where 380 XPaths are longer. Whether such a limit is required is an open question.
- FN-07 (define with a given file) is an unreachable duplicate of FN-06 and adds no requirement.
- Whether node versus field should be chosen explicitly on create and edit (FN-02/FN-03 have no type field) is an open question.

Cosmetic, with no requirement derived: FN-01 back and stepper decoration; FN-04 unlabelled description blocks; FN-08 click handler (`console.log` only).
