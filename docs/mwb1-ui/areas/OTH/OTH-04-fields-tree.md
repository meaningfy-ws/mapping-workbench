# OTH-04 Fields tree (orphan duplicate)

| | |
|---|---|
| Route | `/app/fields-tree` |
| Reached from | nothing: `paths.app.fieldsTree.index` is declared (`mapping_workbench/frontend/src/paths.js:218@6cb1672c`) and never used — URL only |
| Roles | any logged-in, verified user |
| Source | `mapping_workbench/frontend/src/pages/app/fields-tree/index.js:16@6cb1672c`, tree `mapping_workbench/frontend/src/sections/app/tree-view/tree-view.js:25@6cb1672c` |
| Images | `img/OTH-04.png`, `img/OTH-04-expanded.png` |
| Capture | [`captures/OTH-04.json`](../../captures/OTH-04.json) |

![OTH-04](../../img/OTH-04.png)

## Works? What it shows

Works. Title "Tree View", breadcrumb App › Tree View, and the session project's structural elements
as a collapsible tree, each node labelled "<id>: <relative XPath>" (root "ND-Root: /*", then
ND-GazetteReference, ND-BusinessCapability, …). Data: `GET /fields_registry/elements_tree?project=…`.

It renders the same `TreeView` component as `/app/fields-and-nodes/tree-view` (FN area, linked from
the home guide and the menu); this route only adds a heading and breadcrumb.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| OTH-04.E01 | title | link | App | navigate | — | HOME-01 |
| OTH-04.E02 | tree | tree items | (node) | click expands/collapses; the click handler only logs to the console (`tree-view.js:39`) | — | `img/OTH-04-expanded.png` |

Check: 30 interactive nodes = 2 page + 28 shell.

Detail (phase 3): 30 interactive nodes: 2 page nodes (E01, the tree root E02; children are nested in
the root item) and 28 shell nodes.

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/OTH-04.png` | collapsed root |
| expanded | `img/OTH-04-expanded.png` | root expanded: first-level nodes |

## Observations

- Orphan duplicate of the FN tree view (finding, dead-end). Requirement covered by FN, not repeated.
