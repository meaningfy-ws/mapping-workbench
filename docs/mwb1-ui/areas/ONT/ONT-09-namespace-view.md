# ONT-09 View namespace

| | |
|---|---|
| Route | `/app/ontology-namespaces/[id]/view` |
| Reached from | ONT-06.E10 row menu "View" |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/ontology-namespaces/[id]/view.js:28@6cb1672c`; details `sections/app/ontology-namespace/basic-details.js:17@6cb1672c`; backend `ontology/entrypoints/api/routes.py:116@6cb1672c`, `:126` (delete) |
| Images | [`img/ONT-09.png`](../../img/ONT-09.png) (real namespace `epo-not`, id `6b1415ca2e32ad1aeaf7dbf9`), `ONT-09-zz.png` |
| Capture | [`captures/ONT-09.json`](../../captures/ONT-09.json), `ONT-09-zz.json` |

![ONT-09](../../img/ONT-09.png)

## Purpose

Show one namespace (prefix, IRI, Syncable) with Edit and Delete.

## Regions

Back link; header (prefix, id chip); "Details" tab; Details card; action card (Edit, Delete).

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| ONT-09.E01 | top | link | ← Ontology Namespaces | navigate | — | ONT-06 |
| ONT-09.E02 | tabs | tab | Details | the only tab | — | — |
| ONT-09.E03 | details | switch (disabled) | Syncable | read only | — | — |
| ONT-09.E04 | actions | button | Edit | navigate | — | ONT-08 (`basic-details.js:23`) |
| ONT-09.E05 | actions | button | Delete | deletes **at once, no confirmation**, goes to the list | `DELETE /ontology/namespaces/{id}` | ONT-06 (`basic-details.js:31-38`) — not clicked on real data |

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/ONT-09.png` | `epo-not` → `http://data.europa.eu/a4g/ontology#`, Syncable on |
| zz | `img/ONT-09-zz.png` | the ZZ namespace |

## Observations

- Delete here has no confirmation, while the same delete from the ONT-06 row menu asks "Delete It?".
- The page shows nothing about use: how many terms carry the prefix, or which CM rules use it.

## Check

Check: 33 interactive nodes = 5 page + 28 shell.

Default capture: 33 interactive nodes = 5 page nodes (E01–E05), all matched, + 28 shell nodes
(SHELL-01).
