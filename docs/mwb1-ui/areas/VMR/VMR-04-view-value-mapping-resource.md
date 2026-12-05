# VMR-04 View value mapping resource collection

| | |
|---|---|
| Route | `/app/value-mapping-resources/[id]/view` |
| Reached from | nothing in the UI (VMR-01 row menu has no View); URL only |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/value-mapping-resources/[id]/view.js:54@6cb1672c` (unused `mockDataPackages`/`mockDataConceptual` at `:25`); details `mapping_workbench/frontend/src/sections/app/file-manager/file-collection-basic-details.js:19@6cb1672c` |
| Images | `img/VMR-04.png`, `img/VMR-04-edit-click.png`, `img/VMR-04-delete-click.png` |
| Capture | [`captures/VMR-04.json`](../../captures/VMR-04.json) |

![VMR-04](../../img/VMR-04.png)

## Purpose

Show a collection's title and description with Edit and Delete. Both buttons are broken.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| VMR-04.E01 | top | link | ← Value Mapping Resources | navigate | — | VMR-01 |
| VMR-04.E02 | tabs | tab | Details | only tab | — | — |
| VMR-04.E03 | actions | button | Edit | **does nothing**: pushes an empty pathname | — | stays |
| VMR-04.E04 | actions | button | Delete | **throws** `Cannot read properties of undefined (reading 'deleteItem')`; nothing deleted | — | stays |

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/VMR-04.png` | "Default" collection |
| edit-click | `img/VMR-04-edit-click.png` | ZZ collection after Edit: URL unchanged, no request |
| delete-click | `img/VMR-04-delete-click.png` | ZZ collection after Delete: two page errors (see capture), collection still there |

## Observations

- Cause: `FileCollectionBasicDetails` switches on `sectionApi.section` and has a case
  `'resource_collections'` (`file-collection-basic-details.js:49`), but the VMR API's section is
  `'value_mapping_resources'` (`api/resource-collections/index.js:21`); no case matches, so the
  edit path is `""` and `itemctx` is `{}`. The same stale case exists in `file-collection-edit-form.js:68`
  (unused variable there). The switch also references `paths.app.resource_collections`, which does
  not exist.

Check: 32 interactive nodes = 4 page + 28 shell.

Detail: the default capture lists 32 interactive nodes: 4 page nodes (E01–E04) and 28 shell nodes.
