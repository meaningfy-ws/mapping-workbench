# FN-08 Fields and nodes: tree view

| | |
|---|---|
| Route | `/app/fields-and-nodes/tree-view` |
| Reached from | tab "Tree View" on FN-01, FN-06, FN-07; HOME-01.E07 |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/fields-and-nodes/tree-view/index.js:9@6cb1672c`, tree `mapping_workbench/frontend/src/sections/app/tree-view/tree-view.js:14@6cb1672c`; backend `mapping_workbench/backend/fields_registry/entrypoints/api/routes.py:267@6cb1672c` |
| Images | `img/FN-08.png`, `img/FN-08-expanded.png` |
| Capture | [`captures/FN-08.json`](../../captures/FN-08.json) |

![FN-08](../../img/FN-08.png)

## Purpose

See the structural elements as the hierarchy the parent links make: nodes containing nodes and
fields, from `ND-Root` down.

## Regions

Tabs; one tree. Each item reads `<sdk id>: <absolute XPath>`; nodes with children have a chevron,
leaves a dot icon.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| FN-08.E01 | tabs | tab | Overview | navigate | — | FN-01 |
| FN-08.E02 | tabs | tab | Tree View | current tab | — | FN-08 |
| FN-08.E03 | tabs | tab | Define | navigate | — | FN-06 |
| FN-08.E04 | tree | tree item | e.g. "ND-Root: /*" | expands / collapses a node; a click also only logs the event to the console (`tree-view.js:39`) | — | `FN-08/expanded` |

Load: `GET /fields_registry/elements_tree?project=…` (`tree-view.js:25`; `wcm` false, i.e. all
elements, not only those used by CM rules).

Check: 32 interactive nodes = 4 page + 28 shell.

Detail (phase 3): 32 interactive nodes: 4 page nodes (3 tabs, the one visible tree item; matched to
E01–E04) and 28 shell nodes (SHELL-01). More tree items (E04) appear as nodes are expanded.

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/FN-08.png` | only `ND-Root: /*`, collapsed |
| expanded | `img/FN-08-expanded.png` | ND-Root's children: 13 nodes (ND-GazetteReference … ND-RootExtension) then its fields (BT-01-notice … OPT-999) |
| loading / empty / error | not seen | spinner; "no data" block; "error fetching" block (`tree-view.js:50`) |

## Observations

- Read only and a dead end: an item cannot be opened, edited, or linked to FN-04 (finding).
- No search, no expand-all, no node/field filter, no version; the tree mixes nodes and fields under
  a node, nodes first.
