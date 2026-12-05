# VMR-03 Edit value mapping resource collection

| | |
|---|---|
| Route | `/app/value-mapping-resources/[id]/edit` |
| Reached from | VMR-01.E13 (row menu Edit). VMR-04.E03 should lead here but does nothing (FIND below) |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/value-mapping-resources/[id]/edit.js:24@6cb1672c` (copy of TDS-03 with "to be deleted after demo" comment); form `mapping_workbench/frontend/src/sections/app/file-manager/file-collection-edit-form.js:28@6cb1672c` |
| Images | `img/VMR-03.png` |
| Capture | [`captures/VMR-03.json`](../../captures/VMR-03.json) |

![VMR-03](../../img/VMR-03.png)

## Purpose

Rename or describe a collection and open its file manager.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| VMR-03.E01 | top | link | ← Value Mapping Resources | navigate | — | VMR-01 |
| VMR-03.E02 | form | text input `title` | Title * | required, ≤ 255 | — | — |
| VMR-03.E03 | form | textarea `description` | Description | ≤ 2048 | — | — |
| VMR-03.E04 | actions | submit | Update | saves, stays | `PATCH /resource_collections/{id}` | VMR-03 |
| VMR-03.E05 | actions | button | Resources | navigate | — | VMR-05 |
| VMR-03.E06 | actions | link button | Cancel | navigate | — | VMR-01 |

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/VMR-03.png` | "Default" collection, read only (not saved). Update was exercised on the same form in TDS-03 (`updated`) |

## Observations

Identical to TDS-03 apart from the API and labels (same shared form, same hooks-order warning).

Check: 34 interactive nodes = 6 page + 28 shell.

Detail: the default capture lists 34 interactive nodes: 6 page nodes (E01–E06) and 28 shell nodes.
