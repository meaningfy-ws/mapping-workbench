# OTH-05 Fluree (experiment)

| | |
|---|---|
| Route | `/app/fluree` |
| Reached from | nothing (a translation token `nav.fluree` exists, `locales/tokens.js:116`, but no menu uses it) — URL only |
| Roles | any logged-in, verified user |
| Source | `mapping_workbench/frontend/src/pages/app/fluree/index.js:1@6cb1672c`, client `mapping_workbench/frontend/src/api/fluree/index.js@6cb1672c` |
| Images | `img/OTH-05.png` |
| Capture | [`captures/OTH-05.json`](../../captures/OTH-05.json) |

![OTH-05](../../img/OTH-05.png)

## Works? What it shows

Does not work here. An experiment with the Fluree graph database: the page connects from the browser
to a Fluree server at `localhost:58090` (`fluree/index.js:32`) with `@fluree/fluree-client`, lists
"user / secret" pairs, and offers Set Access (writes an access policy for a DID) and Add item (a
drawer with one "Secret" field, ≤ 255, required). No Fluree server runs in this stack, so the fetch
fails (`ERR_CONNECTION_REFUSED`, console) and the page shows "No Data !". Nothing in MWB's backend
uses Fluree.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| OTH-05.E01 | header | button | Set Access | transacts an access policy in Fluree | Fluree `localhost:58090` (fails) | — |
| OTH-05.E02 | header | button | Add item | opens a drawer: Secret, Submit | Fluree (fails) | drawer (not captured) |

Check: 30 interactive nodes = 2 page + 28 shell.

Detail (phase 3): 30 interactive nodes: 2 page nodes (E01, E02) and 28 shell nodes.

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/OTH-05.png` | "Fluree — List", "No Data !" |

## Observations

- Experimental leftover with no link and no backend; no requirement derived (finding, dead-end, with
  OTH-06/07).
