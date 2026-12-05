# OTH-07 Fluree Crypt index2 (experiment, blank)

| | |
|---|---|
| Route | `/app/fluree-crypt/index2` |
| Reached from | nothing — URL only |
| Roles | any logged-in, verified user |
| Source | `mapping_workbench/frontend/src/pages/app/fluree-crypt/index2.js:200@6cb1672c` |
| Images | `img/OTH-07.png` |
| Capture | [`captures/OTH-07.json`](../../captures/OTH-07.json) |

![OTH-07](../../img/OTH-07.png)

## Works? What it shows

Shows nothing: the component returns an empty fragment, so only the shell is drawn. On **every
render** it fires a script against `http://localhost:8090/fdb` (`index2.js:201`): create ledger
`authority/test`, transact a schema and seed data, then query as user and as root, logging results
to the console. With no Fluree server the calls fail (`ERR_CONNECTION_REFUSED`, twice in the
capture because the page rendered twice).

## Active elements

None (0 page nodes).

Check: 28 interactive nodes = 0 page + 28 shell.

Detail (phase 3): 28 interactive nodes, all shell (SHELL-01).

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/OTH-07.png` | the shell with an empty content area |

## Observations

- A side-effecting script in a page body; with a Fluree server present, every visit would try to
  recreate the ledger and re-seed it (finding, with OTH-05/06). No requirement derived.
