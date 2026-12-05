# FN-02 Create a structural element

| | |
|---|---|
| Route | `/app/fields-and-nodes/overview/create` |
| Reached from | FN-01.E09 (Add) |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/fields-and-nodes/overview/create.js:16@6cb1672c`, form `mapping_workbench/frontend/src/sections/app/fields-and-nodes/edit-form.js:18@6cb1672c`; backend `mapping_workbench/backend/fields_registry/entrypoints/api/routes.py:85@6cb1672c`, `mapping_workbench/backend/fields_registry/services/api.py:139@6cb1672c` |
| Images | `img/FN-02.png`, `img/FN-02-empty-submit.png`, `img/FN-02-created.png` |
| Capture | [`captures/FN-02.json`](../../captures/FN-02.json) |

![FN-02](../../img/FN-02.png)

## Purpose

Add one structural element by hand, by typing its SDK id and XPaths, without a sample file.

## Regions

Back link; card "Create Field" with four text fields; action card.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| FN-02.E01 | top | link | ← Fields Overview | navigate | — | FN-01 |
| FN-02.E02 | form | text input `sdk_element_id` | SDK Element ID | required: "SDK Element ID is required" (`edit-form.js:35`) | — | — |
| FN-02.E03 | form | text input `absolute_xpath` | Absolute XPATH | required: "Absolute XPATH is required"; no length limit, no XPath check | — | — |
| FN-02.E04 | form | text input `relative_xpath` | Relative XPATH | optional, free text | — | — |
| FN-02.E05 | form | text input `parent_node_id` | Parent Node ID | optional, free text; not checked against existing nodes | — | — |
| FN-02.E06 | actions | submit button | Create | validates, adds the session project, creates; toast "Element Created" | `POST /fields_registry/elements/create` (201) | FN-01 |
| FN-02.E07 | actions | link button | Cancel | navigate | — | FN-01 |

Check: 35 interactive nodes = 7 page + 28 shell.

Detail (phase 3): 35 interactive nodes: 7 page nodes (E01–E07, all matched) and 28 shell nodes
(SHELL-01).

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/FN-02.png` | empty form |
| empty-submit | `img/FN-02-empty-submit.png` | the two required fields in red with their messages |
| created | `img/FN-02-created.png` | after creating `ZZ capture element` (`/*/cbc:ZZCapture`, `cbc:ZZCapture`, parent `ND-Root`): back on FN-01 with the success toast |

## Observations

- The element id is computed by the backend as a hash of SDK id, parent, XPaths, repeatable and
  project (`services/api.py:147`); creating the same element twice fails with a duplicate-key error.
- The form has no Type, Name, Repeatable or Version: every element made here is a **field** with no
  SDK version (seen on the ZZ record: `element_type: "field"`, `versions: []`), and the card is titled
  "Create Field" whatever is meant (finding).
- Two other create paths exist for the same collection: FN-06/FN-07 (`POST /fields_registry/elements`)
  and the SDK import (FN-05).
