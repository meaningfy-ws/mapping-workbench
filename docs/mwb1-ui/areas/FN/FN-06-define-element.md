# FN-06 Define an element from a sample file

| | |
|---|---|
| Route | `/app/fields-and-nodes/develop` |
| Reached from | SHELL-01.E15 (side rail "Elements Definition"); HOME-01.E05 ("Specify"); tab "Define" on FN-01, FN-08 |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/fields-and-nodes/develop/index.js:45@6cb1672c`; XML viewer `mapping_workbench/frontend/src/sections/app/fields-and-nodes/file.js:189@6cb1672c`; relative XPath `sections/app/fields-and-nodes/relative-xpath-finder.js:5@6cb1672c`; evaluator `sections/app/fields-and-nodes/xpath-evaluator.js:18@6cb1672c`; backend `mapping_workbench/backend/fields_registry/entrypoints/api/routes.py:296@6cb1672c`, `mapping_workbench/backend/fields_registry/services/api.py:131@6cb1672c` |
| Images | `img/FN-06.png`, `img/FN-06-file-select.png`, `img/FN-06-file-loaded.png`, `img/FN-06-xpath-picked.png`, `img/FN-06-parent-node.png`, `img/FN-06-nodes-found.png`, `img/FN-06-empty-save.png` |
| Capture | [`captures/FN-06.json`](../../captures/FN-06.json) |

![FN-06](../../img/FN-06.png)

## Purpose

Define a field or node by pointing at it in a real notice: pick a test data XML file, click an element
in it, and the page fills the absolute XPath, proposes parent nodes, computes the relative XPath and
shows how many nodes the XPath finds in the file. Meant for elements the SDK does not provide.

## Regions

1. Tabs Overview / Tree View / Define.
2. Left: file selector and the XML viewer. Tags of elements already in the registry are highlighted
   (fields yellow, nodes green); the picked XPath gets a blue band.
3. Right: the element form and the "Nodes found" evaluator.
4. Save / Clear.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| FN-06.E01 | tabs | tab | Overview | navigate | — | FN-01 |
| FN-06.E02 | tabs | tab | Tree View | navigate | — | FN-08 |
| FN-06.E03 | tabs | tab | Define | current tab | — | FN-06 |
| FN-06.E04 | left | select | Select File | lists the project's test data files grouped by suite (suite names disabled); loading a file parses it and shows it | `GET /test_data_suites/file_resources_struct_tree?project=…` (on load); `GET /test_data_suites/file_resources/{id}/content` (on pick) | `FN-06/file-loaded` |
| FN-06.E05 | left | clickable spans | (XML tags and attributes) | a tag click sets Absolute xPath to `/*/…` built from the instance path and Type to Field (leaf) or Node; an attribute click appends a step `[name='value']` (without `@`, so it is not an attribute test, `file.js:36`); clears Parent Node and Relative XPath (`index.js:105`) | — | `FN-06/xpath-picked` |
| FN-06.E06 | form | text input `id` | Id * | required, ≤ 255 (`index.js:128`); becomes the record id | — | — |
| FN-06.E07 | form | text input `label` | Label * | required, ≤ 255; stored as `sdk_element_id` (alias `label`, `field_registry.py:217`) | — | — |
| FN-06.E08 | form | textarea `absolute_xpath` | Absolute xPath * | required, ≤ 255; filled by E05 or typed | — | — |
| FN-06.E09 | form | autocomplete (+ Open button) | Parent Node | enabled once an XPath is set; options are registry XPaths that resolve in this file and are a prefix of the absolute XPath (`index.js:160`) | — | `FN-06/parent-node` |
| FN-06.E10 | form | text input (disabled) | Relative XPath | computed from the parent node in the file; errors "Context node not found.", "No nodes found.", "Unable to process xpath." | — | — |
| FN-06.E11 | form | select `element_type` | Type | Node / Field (default Field) | — | — |
| FN-06.E12 | form | accordion | Nodes found: n | evaluates the absolute XPath on the file and lists each match as XML; disabled at 0 | — | `FN-06/nodes-found` |
| FN-06.E13 | actions | submit button | Save | disabled until a file is loaded; validates; toast "Element Saved"; reloads the XPath list; stays | `POST /fields_registry/elements?project_id=…` (not run) | FN-06 |
| FN-06.E14 | actions | button | Clear | resets the form | — | — |

Load: `GET /test_data_suites/file_resources_struct_tree?project=…`, `GET /fields_registry/elements?project=…&page=0`.

Check: 44 interactive nodes = 16 page + 28 shell.

Detail (phase 3): 44 interactive nodes: 16 page nodes (3 tabs, file select and its hidden input, Id,
Label, Absolute xPath, Parent Node input and Open button, Relative XPath, Type select and its hidden
input, Nodes found, Save, Clear; matched to E01–E04, E06–E14) and 28 shell nodes (SHELL-01). E05 is
not in the capture: the XML tags are clickable `span`s without a role, so neither keyboard nor
screen-reader users can reach them.

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/FN-06.png` | empty form, no file; Save disabled |
| file-select | `img/FN-06-file-select.png` | file menu: suites (e.g. "ZZ capture TDS suite", "sampling_eforms_all_can-1.13") with their files |
| file-loaded | `img/FN-06-file-loaded.png` | `pin-buyer_24_published.xml` shown with registry elements highlighted |
| xpath-picked | `img/FN-06-xpath-picked.png` | click on `cbc:WebsiteURI`: Absolute xPath `/*/ext:UBLExtensions/ext:UBLExtension/ext:ExtensionContent/efext:EformsExtension/efac:Organizations/efac:Organization/efac:Company/cbc:WebsiteURI`, Nodes found: 2 |
| parent-node | `img/FN-06-parent-node.png` | Parent Node options, all under `…/efext:EformsExtension` |
| nodes-found | `img/FN-06-nodes-found.png` | the two matching nodes as XML |
| empty-save | `img/FN-06-empty-save.png` | Save with an empty form after loading a file: browser tooltip "Please fill out this field." on Id |

Save was not run: no `ZZ capture` element was created through this page (the one allowed element was
made in FN-02).

## Observations

- **Save is an upsert on the typed Id** (`insert_structural_element` calls `.save()`,
  `services/api.py:131`): typing the id of an existing element silently overwrites it, including its
  versions and SDK data, with no warning (finding, from the code; not run).
- **255-character limit on Absolute xPath** (`index.js:136`): 380 of the 1563 imported elements have
  longer XPaths (longest 494), so this page cannot define or redefine them (finding).
- The XPath built from a click is the path of that element **instance** (e.g. through
  `ext:UBLExtensions/…/efext:EformsExtension`), not the SDK's XPath form with predicates; there is no
  check that it matches the SDK conventions.
- Id and Label are both required but the record gets no name, no version and no value type.
- The component re-parses the file and re-evaluates every registry XPath on each render
  (`index.js:160`, `file.js:194`).
