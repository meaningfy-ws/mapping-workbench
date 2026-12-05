# TM-04 View a triple map fragment

| | |
|---|---|
| Route | `/app/triple-map-fragments/[id]/view` |
| Reached from | no link: the list's row menu has Edit and Delete only (`api/triple-map-fragments/generic.js:21`); only by URL |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/triple-map-fragments/[id]/view.js:26@6cb1672c` |
| Images | `img/TM-04.png` |
| Capture | [`captures/TM-04.json`](../../captures/TM-04.json) (fragment `6b140b8aeb687b428af7d882`) |

![TM-04](../../img/TM-04.png)

## Purpose

Intended: read one fragment. As built: a header with the record id and an empty "Details" tab.

## Regions

Back link; header (`item.title`, which fragments do not have, so empty; id chip); tab Details; empty
grid.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| TM-04.E01 | top | link | ← Triple Map Fragments | navigate | — | TM-01 |
| TM-04.E02 | tabs | tab | Details | the only tab; its panel is empty (`view.js:132`) | — | — |

Load: `GET /generic_triple_map_fragments/{id}` (200).

Check: 30 interactive nodes = 2 page + 28 shell.

Detail (phase 3): 30 interactive nodes: 2 page nodes (E01, E02) and 28 shell nodes (SHELL-01).

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/TM-04.png` | id chip `6b140b8aeb687b428af7d882`, tab Details, nothing else |

## Observations

- Half built and unreachable (finding): no title (the page reads `item.title`, `view.js:90`; the field
  is `triple_map_uri`), no details, no link to it.
- Hooks are called after an early `return` (`view.js:28` before `useItem` at `view.js:36`): React warns
  "change in the order of Hooks" (finding, same as FN-03).
