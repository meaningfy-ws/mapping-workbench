# VMR-06 Create value mapping resource file

| | |
|---|---|
| Route | `/app/value-mapping-resources/[id]/resource-manager/create` |
| Reached from | VMR-05.E02 "Add" |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/value-mapping-resources/[id]/resource-manager/create.js:20@6cb1672c`; form `mapping_workbench/frontend/src/sections/app/file-manager/file-resource-edit-form.js:27@6cb1672c` (same as TDS-06, without the Identifier card) |
| Images | `img/VMR-06.png`, `img/VMR-06-validation.png`, `img/VMR-06-created.png` |
| Capture | [`captures/VMR-06.json`](../../captures/VMR-06.json) |

![VMR-06](../../img/VMR-06.png)

## Purpose

Add one CSV or JSON lookup file to a collection by typing its content or choosing a file.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| VMR-06.E01 | top | link | ← Resource Files | navigate | — | VMR-05 |
| VMR-06.E02 | form | text input `title` | Title * | required, ≤ 255 | — | — |
| VMR-06.E03 | form | textarea `description` | Description | ≤ 2048 | — | — |
| VMR-06.E04 | form | textarea `path` | Path | one per line | — | — |
| VMR-06.E05 | form | text input `filename` | Filename | free text | — | — |
| VMR-06.E06 | form | select | Format * | JSON (default) or CSV | — | — |
| VMR-06.E07 | form | code editor | Content | file text (not in the snapshot) | — | — |
| VMR-06.E08 | form | file input in button | Upload File | choose a file | — | — |
| VMR-06.E09 | actions | submit | Create | creates, toast "Resource File Created" | `POST /resource_collections/{id}/file_resources` | VMR-05 `?fid=<new>` |
| VMR-06.E10 | actions | link button | Cancel | navigate to the collection list | — | VMR-01 |

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/VMR-06.png` | empty form, Format JSON |
| validation | `img/VMR-06-validation.png` | browser "Please fill out this field." on Title |
| created | `img/VMR-06-created.png` | "ZZ capture values.json" with `{"AT": "AUT"}`: `POST` 201, redirected to VMR-05 `?fid=6b141993eb687b428af7e309` |

## Observations

- The back link says "Resource Files" while the page it returns to says "Resource Manager".
- Content is not validated against the format (any text is accepted as JSON or CSV).

Check: 39 interactive nodes = 11 page + 28 shell.

Detail: the default capture lists 39 interactive nodes: 11 page nodes (back link, title, description,
path, filename, format select + input, Upload File label + file input, Create, Cancel — matched to
E01–E10) and 28 shell nodes.
