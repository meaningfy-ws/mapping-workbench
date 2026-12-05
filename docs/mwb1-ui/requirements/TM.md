# Requirements: TM

These requirements come from what screens TM-01 … TM-04 do as built. Each one cites the elements and the code it comes from.
Model: `mapping_workbench/backend/triple_map_fragment/models/entity.py:75@6cb1672c`.

| id | requirement | trace |
|---|---|---|
| REQ-TM-001 | Each project shall hold generic triple map fragments. A fragment is one RML file with a URI (in practice the file name), its content, a format (TTL or YAML), and the mapping packages that use it. | TM-01 table, TM-02.E02–E06; `entity.py:75@6cb1672c` |
| REQ-TM-002 | The user shall list the fragments with URI, packages and creation time. The list can be searched by URI, sorted by URI and creation time, and paged. | TM-01.E03–E05, E13–E14, E24–E25; `triple-map-fragments/index.js:29@6cb1672c` |
| REQ-TM-003 | The user shall read a fragment's content from the list without opening it. | TM-01.E15; `list-table.js@6cb1672c` |
| REQ-TM-004 | The user shall change which mapping packages use a fragment directly from the list. | TM-01.E16–E18; `list-table.js:79@6cb1672c` |
| REQ-TM-005 | The user shall upload several RML files at once in one format. Each file becomes a fragment whose URI is the file name and whose content is the file text. Files are limited to 3 MB. | TM-01.E06–E10; `file-uploader.js:48@6cb1672c` |
| REQ-TM-006 | The user shall create a fragment by giving a URI (required, up to 255 characters), a format (required), the packages that use it, and the content written in a code editor. | TM-02.E02–E07; `edit-form.js:155@6cb1672c` |
| REQ-TM-007 | The user shall check that a TTL fragment's content is valid Turtle syntax before saving. | TM-02.E08, TM-03.E22; `utils/turtle-validator@6cb1672c` |
| REQ-TM-008 | The user shall edit a fragment's URI, format, packages and content. | TM-03.E05–E08, E20; `edit-form.js:110@6cb1672c` |
| REQ-TM-009 | The user shall delete a fragment after a confirmation. | TM-01.E21–E23; `generic.js@6cb1672c` |
| REQ-TM-010 | The user shall test a fragment on a sample notice. The user chooses a test data file, and optionally a mapping package or "this fragment only", then runs the transformation and reads the resulting RDF next to the source XML. | TM-03.E09–E13, E21; `routes.py:356@6cb1672c`, `transform_test_data.py:94@6cb1672c` |
| REQ-TM-011 | The system shall keep a history of a fragment's test runs and let the user compare the current RDF result with an earlier run. | TM-03.E14–E15; `routes.py:377@6cb1672c` |
| REQ-TM-012 | Running a test shall store the result as the test data file's RDF manifestation and in the test data history. (As built, testing changes shared test data.) | TM-03.E21; `transform_test_data.py:124@6cb1672c`, `:139`, `:142` |
| REQ-TM-013 | The user may build a fragment's triple maps in a form (subject, predicate-object maps, logical source), with a browser of the structural elements that conceptual mapping rules use, and save the generated Turtle as the fragment's content. | TM-03.E16–E19, E24; `build-form.js:64@6cb1672c` |
| REQ-TM-014 | The Mapping Rules and Vocabulary Resources lists shall be reachable from one another as tabs of the Technical Mappings stage. | TM-01.E01–E02 |

Not derived from the build, because the build contradicts itself or does not show it:
- TM-04 (view) has no link to it and shows nothing, so no requirement is derived from it.
- REQ-TM-012 records behaviour as built. Whether a test run should overwrite shared test data is an open question.
- Validation of RML semantics, as opposed to Turtle syntax, is not present.

Cosmetic, with no requirement derived: TM-03 MUI select warnings; the experimental editor's console errors; the target of Cancel.
