# TDS-06 Create test data file

| | |
|---|---|
| Route | `/app/test-data-suites/[id]/resource-manager/create` |
| Reached from | TDS-05.E02 "Add" |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/test-data-suites/[id]/resource-manager/create.js:39@6cb1672c`; form `mapping_workbench/frontend/src/sections/app/file-manager/file-resource-edit-form.js:27@6cb1672c` (shared with VMR-06/07 and the SPARQL/SHACL file pages) |
| Images | `img/TDS-06.png`, `img/TDS-06-validation.png`, `img/TDS-06-created.png` |
| Capture | [`captures/TDS-06.json`](../../captures/TDS-06.json) |

![TDS-06](../../img/TDS-06.png)

## Purpose

Add one test data file to a suite, by typing or pasting its content or by choosing a file.

## Regions

Back link; card "Create Test Data File Resource" (Title, Description, Path, Filename, Format,
Content editor, Upload File); extra card (Identifier); action card (Create, Cancel).

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| TDS-06.E01 | top | link | ← Test Data File Resources | navigate | — | TDS-05 |
| TDS-06.E02 | form | text input `title` | Title * | required, ≤ 255 (`file-resource-edit-form.js:65`) | — | — |
| TDS-06.E03 | form | textarea `description` | Description | ≤ 2048 | — | — |
| TDS-06.E04 | form | textarea `path` | Path | one entry per line, sent comma-joined | — | — |
| TDS-06.E05 | form | text input `filename` | Filename | free text; overwritten by the uploaded file's name on the server | — | — |
| TDS-06.E06 | form | select | Format * | XML (default) or JSON; also sets the editor's syntax | — | — |
| TDS-06.E07 | form | code editor (CodeMirror) | Content | file content; not in the snapshot (content-editable) | — | — |
| TDS-06.E08 | form | file input in button | Upload File | picks a file; its content replaces Content on the server | — | — |
| TDS-06.E09 | extra | text input `identifier` | Identifier * | marked required in the UI but not in the Yup schema (`create.js:30`) | — | — |
| TDS-06.E10 | actions | submit button | Create | validates, creates, toast "Test Data File Resource Created" | `POST /test_data_suites/{id}/file_resources` (multipart) | TDS-05 `?fid=<new>` |
| TDS-06.E11 | actions | link button | Cancel | navigate — to the **suite list**, not back to the file manager | — | TDS-01 |

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/TDS-06.png` | empty form, Format XML |
| validation | `img/TDS-06-validation.png` | empty Create: browser "Please fill out this field." on Title |
| created | `img/TDS-06-created.png` | "ZZ capture file.xml" with content `<root><a>zz</a></root>`: `POST` 201 and success toast; the capture ended before the redirect |

## Observations

- Cancel leads to TDS-01, the back link to TDS-05: two exits, two places (`file-resource-edit-form.js:313`).
- Upload File stores the chosen file by mutating `formik.values` directly (`file-resource-edit-form.js:119`),
  so the form does not re-render to show the file was picked beyond the native input text.
- Two places to give content (editor and file) with no indication which one wins (the file, server
  side: `mapping_workbench/backend/file_resource/models/file_resource.py:45@6cb1672c`).

Check: 40 interactive nodes = 12 page + 28 shell.

Detail: the default capture lists 40 interactive nodes: 12 page nodes (back link, title, description,
path, filename, format select + its input, Upload File label + file input, identifier, Create,
Cancel — matched to E01–E11; the editor E07 is not in the snapshot) and 28 shell nodes (SHELL-01).
