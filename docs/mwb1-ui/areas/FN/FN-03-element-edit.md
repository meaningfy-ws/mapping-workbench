# FN-03 Edit a structural element

| | |
|---|---|
| Route | `/app/fields-and-nodes/overview/[id]/edit` (`id` = structural element id, a 40-hex hash) |
| Reached from | FN-01.E18 (row menu Edit) |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/fields-and-nodes/overview/[id]/edit.js:20@6cb1672c`, form `mapping_workbench/frontend/src/sections/app/fields-and-nodes/edit-form.js:18@6cb1672c`; backend `mapping_workbench/backend/fields_registry/entrypoints/api/routes.py:99@6cb1672c` |
| Images | `img/FN-03.png`, `img/FN-03-empty-submit.png`, `img/FN-03-updated.png` |
| Capture | [`captures/FN-03.json`](../../captures/FN-03.json) |

![FN-03](../../img/FN-03.png)

## Purpose

Correct the SDK id, XPaths or parent of one element.

## Regions

Back link; header (SDK id, id chip); card "Edit Field" (same four fields as FN-02); action card.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| FN-03.E01 | top | link | ← Fields Overview | navigate | — | FN-01 |
| FN-03.E02 | form | text input `sdk_element_id` | SDK Element ID | required | — | — |
| FN-03.E03 | form | text input `absolute_xpath` | Absolute XPATH | required | — | — |
| FN-03.E04 | form | text input `relative_xpath` | Relative XPATH | optional | — | — |
| FN-03.E05 | form | text input `parent_node_id` | Parent Node ID | optional | — | — |
| FN-03.E06 | actions | submit button | Update | saves; toast "Element Updated"; stays on the page | `PATCH /fields_registry/elements/{id}` | FN-03 |
| FN-03.E07 | actions | link button | Cancel | navigate | — | FN-01 |

Load: `GET /fields_registry/elements/{id}`.

Check: 35 interactive nodes = 7 page + 28 shell.

Detail (phase 3): 35 interactive nodes: 7 page nodes (E01–E07) and 28 shell nodes (SHELL-01).

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/FN-03.png` | `BT-01(c)-Procedure` with its XPaths and parent `ND-LocalLegalBasisWithID` |
| empty-submit | `img/FN-03-empty-submit.png` | the ZZ element with both required fields cleared: required messages, nothing sent |
| updated | `img/FN-03-updated.png` | the ZZ element after changing Relative XPATH to `cbc:ZZCaptureEdited`: toast "Element Updated" |

## Observations

- The record id is not recomputed on edit, so it no longer matches the hash of its content; a later
  SDK import of the same element creates a second record instead of adding a version.
- Hooks are called after an early `return` (`edit.js:22` before `useItem` at `edit.js:30`): React
  warns "change in the order of Hooks", and in one of three captures the page stayed blank after the
  data had loaded (finding).
- Name, value type, legal type, repeatable, versions cannot be edited here; they come only from the
  SDK import.
