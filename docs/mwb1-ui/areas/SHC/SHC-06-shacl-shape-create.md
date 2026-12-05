# SHC-06 Create SHACL shape file (file resource)

| | |
|---|---|
| Route | `/app/shacl-test-suites/[id]/resource-manager/create` |
| Reached from | SHC-05.E04 |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/shacl-test-suites/[id]/resource-manager/create.js:20@6cb1672c`; form `mapping_workbench/frontend/src/sections/app/file-manager/file-resource-edit-form.js:27@6cb1672c` |
| Images | `img/SHC-06.png`, `img/SHC-06-empty-submit.png`, `img/SHC-06-created.png` |
| Capture | [`captures/SHC-06.json`](../../captures/SHC-06.json) and one per state |

![SHC-06](../../img/SHC-06.png)

## Purpose

Write (or attach) a new SHACL shapes file in Turtle and add it to the suite. Same form as SPQ-06
without the Type field; the editor highlights Turtle.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| SHC-06.E01 | Header | link | ← SHACL Test File Resources | navigate | — | SHC-05 |
| SHC-06.E02 | Form | text field | Title * | required, max 255 | — | — |
| SHC-06.E03 | Form | text area | Description | max 2048 | — | — |
| SHC-06.E04 | Form | text area | Path | one segment per line | — | — |
| SHC-06.E05 | Form | text field | Filename | free text | — | — |
| SHC-06.E06 | Form | select | Format * | `SHACL.TTL` only | — | — |
| SHC-06.E07 | Form | code editor | Content | Turtle; saved as `content`, which the SHACL validator reads (`backend/package_validator/adapters/shacl_validator.py:70`) | — | — |
| SHC-06.E08 | Form | file button | Upload File | sends a file with the form | — | — |
| SHC-06.E09 | Actions | submit | Create | creates; toast; navigates to the list | `POST /shacl_test_suites/{id}/file_resources` | SHC-05 |
| SHC-06.E10 | Actions | link button | Cancel | navigates to the suite list, not SHC-05 | — | SHC-01 |

Check: 39 interactive nodes = 11 page + 28 shell.

Detail (phase 3): 39 interactive nodes: 11 page nodes (E01–E10 plus the select's hidden input), all
matched; 28 shell nodes. The editor is not counted.

## States

| State | Image | Notes |
|---|---|---|
| default | `img/SHC-06.png` | empty form, Format SHACL.TTL |
| empty-submit | `img/SHC-06-empty-submit.png` | browser bubble on Title |
| created | `img/SHC-06-created.png` | "ZZ capture shape", `zz_capture_shape.ttl`, one `sh:NodeShape` targeting `epo:Notice` (text of the scratchpad file `zz_capture_shape.ttl`, typed into the editor): `POST` 201 |

## Observations

- No Turtle/SHACL syntax check on save; a broken file is found only when a package is processed.
- Unlike SPARQL, the stored text (`content`) is what validation uses, so SHC-07 shows the effective
  shapes.
