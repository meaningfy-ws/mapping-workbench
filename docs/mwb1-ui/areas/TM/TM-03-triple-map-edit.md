# TM-03 Edit and test a triple map fragment

| | |
|---|---|
| Route | `/app/triple-map-fragments/[id]/edit` |
| Reached from | TM-01.E20 (row menu Edit) |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/triple-map-fragments/[id]/edit.js:22@6cb1672c`, form `mapping_workbench/frontend/src/sections/app/generic-triple-map-fragment/edit-form.js:110@6cb1672c`, experimental editor `mapping_workbench/frontend/src/sections/app/generic-triple-map-fragment/build-form.js@6cb1672c`; transform `mapping_workbench/backend/test_data_suite/entrypoints/api/routes.py:356@6cb1672c`, `mapping_workbench/backend/test_data_suite/services/transform_test_data.py:94@6cb1672c` |
| Images | `img/TM-03.png`, `img/TM-03-zz.png`, `img/TM-03-validate.png`, `img/TM-03-updated.png`, `img/TM-03-test-tab.png`, `img/TM-03-editor-tab.png` |
| Capture | [`captures/TM-03.json`](../../captures/TM-03.json) (fragment `Tender-can_v1.9+.rml.ttl`) |

![TM-03](../../img/TM-03.png)

## Purpose

Change a fragment's URI, format, packages and content, and try it on a sample notice: transform one
test data file and read the RDF it produces, compared with earlier runs.

## Regions

Back link; header (URI); tabs **Edit Triple Map Fragment** / **Test Triple Map Fragment** /
**Triple Map Editor (experimental)**; the tab's card; action card (Update, Update and Transform,
Validate, Cancel; the editor tab has its own Update, Validate, Cancel).

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| TM-03.E01 | top | link | ← Triple Map Fragments | navigate | — | TM-01 |
| TM-03.E02 | tabs | tab | Edit Triple Map Fragment | default tab | — | — |
| TM-03.E03 | tabs | tab | Test Triple Map Fragment | test tab | — | `TM-03/test-tab` |
| TM-03.E04 | tabs | tab | Triple Map Editor (experimental) | form-based editor | `GET /fields_registry/elements_tree?project=…&wcm=1` | `TM-03/editor-tab` |
| TM-03.E05 | edit tab | text input `triple_map_uri` | URI * | required, ≤ 255 | — | — |
| TM-03.E06 | edit tab | select | Format * | TTL / YAML, required | — | — |
| TM-03.E07 | edit tab | checkboxes | All Packages / each package | the fragment's packages | — | — |
| TM-03.E08 | edit tab | code editor | (content) | the RML text | — | — |
| TM-03.E09 | test tab | checkbox | Use only this Triple Map Fragment | transform with this fragment alone; unchecked = with all the project's (or the chosen package's) fragments | — | — |
| TM-03.E10 | test tab | select | Select Test Data | test data files grouped by suite; defaults to the last tested file or the first file | `GET /test_data_suites/file_resources/{id}/content` | — |
| TM-03.E11 | test tab | select | Mapping Package | optional package whose fragments and resources are used | — | — |
| TM-03.E12 | test tab | accordion | Test Data Content | the selected XML, read only | — | — |
| TM-03.E13 | test tab | accordion | RDF Result | the last result, read only; disabled until there is one; warning "Our service could not generate the RDF by using the provided resources." when empty | — | — |
| TM-03.E14 | test tab | button | Show Compare / Hide Compare | shown when there are earlier runs; switches the RDF Manifestation viewer to a diff | `GET /generic_triple_map_fragments/{id}/transform/history?project=…` (on load) | — |
| TM-03.E15 | test tab | select | Transform Date | earlier run to compare with | — | — |
| TM-03.E16 | editor tab | tabs | Form / Code | form view of the parsed triple maps; Code shows the stored text | — | — |
| TM-03.E17 | editor tab | form controls | Triple Map (URI select, +), Add ▾ (Subject, Predicate, Source), per-item fields and delete | build triple maps in a form | — | — |
| TM-03.E18 | editor tab | switch | Show File | shows the Turtle built from the form instead of the browser | — | — |
| TM-03.E19 | editor tab | switch + tree | Elements with Conceptual Mappings | tree of structural elements, only those used by CM rules when on | `GET /fields_registry/elements_tree?…&wcm=1` | — |
| TM-03.E20 | actions | submit button | Update | saves URI, format, packages, content; toast "Triple Map Fragment updated" | `PATCH /generic_triple_map_fragments/{id}` | TM-03 |
| TM-03.E21 | actions | button | Update and Transform | saves, then transforms the selected test data file; error "Select Test Data" when none (not run) | `PATCH /generic_triple_map_fragments/{id}`, then `POST /test_data_suites/file_resources/{test_data_id}/transform/generic_triple_map/{id}` (query `use_this_triple_map=1`, `mapping_package_id` only when set) | TM-03 (test tab) |
| TM-03.E22 | actions | button | Validate | TTL only (edit tab): Turtle syntax check in the browser: "TTL file is valid." or the error | — | `TM-03/validate` |
| TM-03.E23 | actions | link button | Cancel | navigate | — | TM-01 |
| TM-03.E24 | editor tab actions | buttons | Update / Validate / Cancel | Update saves the Turtle built by the form as the content (`build-form.js:64`); Validate checks it; Cancel → TM-01 | `PATCH /generic_triple_map_fragments/{id}` | — |

Load: `GET /test_data_suites/file_resources_struct_tree?project=…`, `GET /generic_triple_map_fragments/{id}`,
`GET /test_data_suites/file_resources/{first file}/content`, `GET …/{id}/transform/history`,
`GET /mapping_packages?project=…`.

Check: 43 interactive nodes = 15 page + 28 shell.

Detail (phase 3): 43 interactive nodes in the default (edit tab): 15 page nodes (back link, 3 tabs,
URI, Format select and its hidden input, two package rows each with its checkbox input, Update,
Update and Transform, Validate, Cancel; matched to E01–E07, E20–E23) and 28 shell nodes (SHELL-01).
The code editor (E08) is a `contenteditable`, not listed; E09–E19, E24 are in the other tabs.

## What "Update and Transform" does (from the code; not run)

`routes.py:356` → `transform_test_data_file_resource` (`transform_test_data.py:94`) runs the RML Mapper
on the test data file with the fragment alone (E09 checked) or with all mappings of the project /
chosen package, then:

1. **overwrites the test data file's `rdf_manifestation`** and saves the file
   (`transform_test_data.py:124`, `:139`), and adds a test-data transform history entry (`:142`);
2. stores the run on the fragment (`latest_transformed_test_data`) and adds a fragment transform
   history entry (`routes.py:377–392`).

So testing is **not read only**: even on a fragment of one's own it rewrites the RDF of a shared,
imported test data file. Per the brief it was captured up to the button and not clicked (TM-03
on the ZZ fragment: `img/TM-03-test-tab.png`).

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/TM-03.png` | `Tender-can_v1.9+.rml.ttl`, TTL, both package boxes checked, content |
| zz | `img/TM-03-zz.png` | the ZZ fragment (content `# ZZ`) |
| validate | `img/TM-03-validate.png` | "TTL file is valid." under the editor |
| updated | `img/TM-03-updated.png` | ZZ URI changed to `ZZ capture fragment edited.rml.ttl`, toast "Triple Map Fragment updated" |
| test-tab | `img/TM-03-test-tab.png` | "Use only this Triple Map Fragment" unchecked, Select Test Data and Mapping Package empty, RDF Result disabled, empty RDF Manifestation viewer |
| editor-tab | `img/TM-03-editor-tab.png` | Form / Code tabs, one empty "Triple Map" with URI select and Add ▾; right: Show File off, Conceptual Mapping Browser with ND-Root |

## Observations

- Testing writes shared data and by default runs **all** mappings, not the fragment under edit
  (finding).
- The test tab's Select Test Data shows empty although a file is selected and its content loaded
  (MUI "out-of-range value" warnings); the Mapping Package select warns about a `null` value.
- The experimental editor logs nine MUI errors ("getOptionLabel … returned object") on open; it is labelled experimental.
- Cancel targets `paths.app.specific_triple_map_fragments.index` (`edit-form.js:503`), which happens to
  be the same route.
- The view page TM-04 is not linked from here.
