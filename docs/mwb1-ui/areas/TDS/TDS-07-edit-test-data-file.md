# TDS-07 Edit test data file (XML and its RDF transformation)

| | |
|---|---|
| Route | `/app/test-data-suites/[id]/resource-manager/[fid]/edit` |
| Reached from | TDS-05.E08, E11; TDS-01.E19; outside the area: mapping package state file list (`sections/app/mapping-package/state/file-list.js:81`), notice links in package reports (`sections/app/mapping-package/state/utils.js:356`, opens a new tab), XPath validation report (`sections/app/xpath-validation-report/xpath-elements.js:95`) |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/test-data-suites/[id]/resource-manager/[fid]/edit.js:179@6cb1672c` (extra form at `:55`); form `mapping_workbench/frontend/src/sections/app/file-manager/file-resource-edit-form.js:27@6cb1672c` |
| Images | `img/TDS-07.png`, `img/TDS-07-transform-checked.png`, `img/TDS-07-updated.png`, `img/TDS-07-rdf-edit.png` |
| Capture | [`captures/TDS-07.json`](../../captures/TDS-07.json) |

![TDS-07](../../img/TDS-07.png)

## Purpose

Read and edit one test data file — its XML source and the RDF (Turtle) produced by the last
transformation — and optionally re-transform it with a chosen mapping package on save. This is the
page package reports link to when a notice fails.

## Regions

1. Back link; header (file title, file id chip).
2. Card "Edit Test Data File Resource": Title, Description, Path, Filename, Format, Content (XML
   editor, 600 px, resizable), Upload File. "Show Compare" appears above Content when transform
   history exists.
3. Extra card: Identifier; "Transform Test Data" checkbox; Mapping Package select (disabled until
   the checkbox is on); "Show Compare" (when history exists); RDF Manifestation (Turtle editor).
4. Action card: Update, Cancel.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| TDS-07.E01 | top | link | ← Test Data File Resources | navigate | — | TDS-05 |
| TDS-07.E02 | form | text input `title` | Title * | required, ≤ 255 | — | — |
| TDS-07.E03 | form | textarea `description` | Description | ≤ 2048 | — | — |
| TDS-07.E04 | form | textarea `path` | Path | one per line (shows the suite folder name for imported files) | — | — |
| TDS-07.E05 | form | text input `filename` | Filename | free text | — | — |
| TDS-07.E06 | form | select | Format * | XML / JSON | — | — |
| TDS-07.E07 | form | button | Show Compare / Hide Compare | only when `transform/history` has ≥ 2 entries; switches Content to a diff against the input of an earlier run | — | — |
| TDS-07.E08 | form | select | Process Date | earlier transformation runs (dates in the user's time zone) | — | — |
| TDS-07.E09 | form | code editor | Content | the XML | — | — |
| TDS-07.E10 | form | file input in button | Upload File | replace content from a file | — | — |
| TDS-07.E11 | extra | text input `identifier` | Identifier * | required in the UI only | — | — |
| TDS-07.E12 | extra | checkbox | Transform Test Data | on save, transform the file with the selected package (server side) | — | — |
| TDS-07.E13 | extra | select `mapping_package_id` | Mapping Package | enabled by E12; preset to the package of the last transformation | `GET /mapping_packages?project=…` | — |
| TDS-07.E14 | extra | button + select | Show Compare / Process Date | as E07/E08, for the RDF output (diff against `out_manifestation` of an earlier run) | — | — |
| TDS-07.E15 | extra | code editor | RDF Manifestation | the Turtle produced by the last transformation; **editing it breaks the form** (below) | — | — |
| TDS-07.E16 | actions | submit button | Update | saves; with E12 on, the server also runs the transformation; reloads the page | `PATCH /test_data_suites/file_resources/{fid}` (multipart; `transform_test_data`, `mapping_package_id`) | TDS-07 |
| TDS-07.E17 | actions | link button | Cancel | navigate to the suite list | — | TDS-01 |

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/TDS-07.png` | `178056-2025.xml` of `sampling_eforms_all_can-1.13`: XML (Contract Award Notice) and its RDF manifestation (prefixes then `epo:` triples); package preset; no history, so no Compare |
| transform-checked | `img/TDS-07-transform-checked.png` | checkbox on, package select enabled (not saved) |
| updated | `img/TDS-07-updated.png` | ZZ file description changed: `PATCH` 200, page reloaded |
| rdf-edit | `img/TDS-07-rdf-edit.png` | ZZ file after typing in RDF Manifestation: Format and Content emptied, inputs switch to uncontrolled (console), Update sends nothing |

On load: `GET /test_data_suites/file_resources/{fid}`, `GET …/file_resources/{fid}/transform/history?project=…`,
`GET /mapping_packages?project=…`.

## Observations

- **Editing RDF Manifestation wipes the form.** Its `onChange` calls `formik.setValues('rdf_manifestation', value)`
  (`edit.js:149`, `:155`) — `setValues` with a string replaces all form values. The same call is
  wired to the Content diff editor in compare mode (`file-resource-edit-form.js:246`). After one
  keystroke the form is empty and Update does nothing (no request; `captures/TDS-07-rdf-edit.json`).
- The RDF output is shown in an editable editor although the server regenerates it on transform;
  whether a hand edit is saved at all is moot given the bug above.
- MUI warns that the package id is out of range for the select while packages load (console).
- Cancel goes to TDS-01, not TDS-05.
- Transform history is empty for every file in this project (the package processing run had not
  produced history at capture time), so Compare was not seen.

Check: 43 interactive nodes = 15 page + 28 shell.

Detail: the default capture lists 43 interactive nodes: 15 page nodes (back link, title, description,
path, filename, format select + input, Upload File label + input, identifier, transform checkbox,
package select + input, Update, Cancel — matched to E01–E17; editors E09, E15 and the Compare
controls are not in the snapshot) and 28 shell nodes (SHELL-01).
