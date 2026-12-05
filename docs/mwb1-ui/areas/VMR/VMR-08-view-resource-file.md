# VMR-08 View value mapping resource file (shows the collection)

| | |
|---|---|
| Route | `/app/value-mapping-resources/[id]/resource-manager/[fid]/view` |
| Reached from | nothing links here; URL only |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/value-mapping-resources/[id]/resource-manager/[fid]/view.js:29@6cb1672c`; details `mapping_workbench/frontend/src/sections/app/file-manager/file-collection-basic-details.js:19@6cb1672c` |
| Images | `img/VMR-08.png` |
| Capture | [`captures/VMR-08.json`](../../captures/VMR-08.json) |

![VMR-08](../../img/VMR-08.png)

## Purpose

Meant to show one file; as built it loads the collection (`useItem(sectionApi, id)`, `view.js:39`;
`fid` unused) and renders the same card as VMR-04, with the same broken buttons.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| VMR-08.E01 | top | link | ← Value Mapping Resources | navigate | — | VMR-01 |
| VMR-08.E02 | tabs | tab | Details | only tab | — | — |
| VMR-08.E03 | actions | button | Edit | does nothing (as VMR-04.E03) | — | stays |
| VMR-08.E04 | actions | button | Delete | throws (as VMR-04.E04) | — | stays |

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/VMR-08.png` | route of file `zz-capture-values.csv`, page shows "ZZ capture VMR collection"; only `GET /resource_collections/{id}` |

Check: 32 interactive nodes = 4 page + 28 shell.

Detail: the default capture lists 32 interactive nodes: 4 page nodes (E01–E04) and 28 shell nodes.
