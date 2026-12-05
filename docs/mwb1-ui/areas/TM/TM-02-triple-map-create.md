# TM-02 Create a triple map fragment

| | |
|---|---|
| Route | `/app/triple-map-fragments/create` |
| Reached from | TM-01.E11 (Add) |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/triple-map-fragments/create.js:18@6cb1672c`, form `mapping_workbench/frontend/src/sections/app/generic-triple-map-fragment/edit-form.js:110@6cb1672c` |
| Images | `img/TM-02.png`, `img/TM-02-empty-submit.png`, `img/TM-02-format.png`, `img/TM-02-created.png` |
| Capture | [`captures/TM-02.json`](../../captures/TM-02.json) |

![TM-02](../../img/TM-02.png)

## Purpose

Write a new RML fragment in the browser: give it a URI and format, choose the packages that use it,
type the content.

## Regions

Back link; card "Create Triple Map Fragment" (URI, Format, Mapping Packages, code editor, validation
message); action card.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| TM-02.E01 | top | link | ← Triple Map Fragments | navigate | — | TM-01 |
| TM-02.E02 | form | text input `triple_map_uri` | URI * | required ("URI is required"), ≤ 255 (`edit-form.js:155`); any text, not checked as a URI | — | — |
| TM-02.E03 | form | select | Format * | TTL / YAML, default TTL; required; switches the editor's syntax mode | — | `TM-02/format` |
| TM-02.E04 | form | checkbox | All Packages | selects / clears all packages | `GET /mapping_packages?project=…` (on load) | — |
| TM-02.E05 | form | checkbox (per package) | Package eForms all subtypes, SDK v1.13, ePO 4.0.0 | adds the package to `refers_to_mapping_package_ids` | — | — |
| TM-02.E06 | form | code editor (CodeMirror) | (content) | the RML text; not required | — | — |
| TM-02.E07 | actions | submit button | Create | creates; toast "Triple Map Fragment created" | `POST /generic_triple_map_fragments` (201) | TM-01 (`?id=<new id>`) |
| TM-02.E08 | actions | button | Validate | shown for TTL: parses the content in the browser (`utils/turtle-validator`) and shows "TTL file is valid." or the parse error under the editor | — | — |
| TM-02.E09 | actions | link button | Cancel | navigate (to `paths.app.specific_triple_map_fragments.index`, the same route) | — | TM-01 |

Check: 39 interactive nodes = 11 page + 28 shell.

Detail (phase 3): 39 interactive nodes: 11 page nodes (back link, URI, Format select and its hidden
input, two package rows each with its checkbox input, Create, Validate, Cancel; matched to E01–E05,
E07–E09) and 28 shell nodes (SHELL-01). The CodeMirror editor (E06) is a `contenteditable` and is
not listed by the capture.

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/TM-02.png` | empty URI, TTL, no package checked, empty editor |
| empty-submit | `img/TM-02-empty-submit.png` | browser tooltip "Please fill out this field." on URI; the page scrolled so the field sits under the sticky shell header |
| format | `img/TM-02-format.png` | Format menu TTL / YAML |
| created | `img/TM-02-created.png` | after creating `ZZ capture fragment.rml.ttl` (content `# ZZ`, no package): back on TM-01 with `?id=6b14194feb687b428af7e306` and the toast |

## Observations

- After create the user lands on the list, not on the new fragment; the `?id=` in the URL is not used.
- No package is preselected, so a fragment can be created that no package uses and that no package processing will apply.
- Validate checks Turtle syntax only, not RML (no check that the triple maps, logical sources or
  references are valid).
