# OTH-06 Fluree Crypt (experiment)

| | |
|---|---|
| Route | `/app/fluree-crypt` |
| Reached from | nothing — URL only |
| Roles | any logged-in, verified user |
| Source | `mapping_workbench/frontend/src/pages/app/fluree-crypt/index.js:1@6cb1672c`, client `mapping_workbench/frontend/src/api/fluree-crypt/index.js@6cb1672c` |
| Images | `img/OTH-06.png` |
| Capture | [`captures/OTH-06.json`](../../captures/OTH-06.json) |

![OTH-06](../../img/OTH-06.png)

## Works? What it shows

Does not work here. A second Fluree experiment, against a Fluree v2 HTTP API at
`http://localhost:8090/fdb/authority/test` (`fluree-crypt/index.js:51`): it queries a ledger as a
user and as root, and lists items with `@id`, `@type` and `schema:description`. No server answers,
so the page shows "No Data !" and the console logs `Failed to fetch`.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| OTH-06.E01 | header | button | Refresh | re-runs the user and root queries | Fluree `localhost:8090` (fails) | — |
| OTH-06.E02 | header | button | Add item | drawer: Id*, Type*, Description, Submit | Fluree (fails) | drawer (not captured) |
| OTH-06.E03 | header | button | Create DB | creates ledger `authority/test`, transacts a schema and seed data | Fluree (fails) | — |

Check: 31 interactive nodes = 3 page + 28 shell.

Detail (phase 3): 31 interactive nodes: 3 page nodes (E01–E03) and 28 shell nodes.

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/OTH-06.png` | "Fluree Crypt — List", "No Data !" |

## Observations

- Experimental leftover (finding, with OTH-05). No requirement derived.
