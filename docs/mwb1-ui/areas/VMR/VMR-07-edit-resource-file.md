# VMR-07 Edit value mapping resource file

| | |
|---|---|
| Route | `/app/value-mapping-resources/[id]/resource-manager/[fid]/edit` |
| Reached from | VMR-05.E06, E09; VMR-01.E15 |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/value-mapping-resources/[id]/resource-manager/[fid]/edit.js:47@6cb1672c`; form `mapping_workbench/frontend/src/sections/app/file-manager/file-resource-edit-form.js:27@6cb1672c` |
| Images | `img/VMR-07.png`, `img/VMR-07-updated.png` |
| Capture | [`captures/VMR-07.json`](../../captures/VMR-07.json) |

![VMR-07](../../img/VMR-07.png)

## Purpose

Read and change one lookup file's metadata and content.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| VMR-07.E01 | top | link | ← Resource Files | navigate | — | VMR-05 |
| VMR-07.E02 | form | text input `title` | Title * | required, ≤ 255 | — | — |
| VMR-07.E03 | form | textarea `description` | Description | ≤ 2048 | — | — |
| VMR-07.E04 | form | textarea `path` | Path | one per line | — | — |
| VMR-07.E05 | form | text input `filename` | Filename | free text | — | — |
| VMR-07.E06 | form | select | Format * | CSV / JSON | — | — |
| VMR-07.E07 | form | code editor | Content | file text | — | — |
| VMR-07.E08 | form | file input in button | Upload File | replace from a file | — | — |
| VMR-07.E09 | actions | submit | Update | saves and reloads the page | `PATCH /resource_collections/file_resources/{fid}` | VMR-07 |
| VMR-07.E10 | actions | link button | Cancel | navigate to the collection list | — | VMR-01 |

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/VMR-07.png` | `zz-capture-values-2.csv`: CSV content (`code,uri` + 2 rows), Format CSV |
| updated | `img/VMR-07-updated.png` | the first ZZ CSV with description "edited by capture": `PATCH` 200, page reloaded |

## Observations

- No compare / history here (`FileResourcesApi.getFileHistory` is only wired for TDS).
- Filename stays empty after an upload through the dialog: the dialog does not send `filename`, and
  the server derives it only when a `filename` field is present (`backend/file_resource/models/file_resource.py:37`).

Check: 39 interactive nodes = 11 page + 28 shell.

Detail: the default capture lists 39 interactive nodes: 11 page nodes (matched to E01–E10; the editor
is not in the snapshot) and 28 shell nodes.
