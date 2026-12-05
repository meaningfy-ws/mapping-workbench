# ONT-12 Edit custom namespace

| | |
|---|---|
| Route | `/app/ontology-namespaces-custom/[id]/edit` |
| Reached from | no link in the UI (URL only): the custom namespace row menu has Delete only |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/ontology-namespaces-custom/[id]/edit.js:20@6cb1672c`; form `sections/app/ontology-namespace-custom/edit-form.js:21@6cb1672c`; backend `ontology/entrypoints/api/routes.py:176@6cb1672c` |
| Images | [`img/ONT-12.png`](../../img/ONT-12.png), `ONT-12-invalid-uri.png` |
| Capture | [`captures/ONT-12.json`](../../captures/ONT-12.json), `ONT-12-invalid-uri.json` |

Captured on the ZZ custom namespace `6b141832eb687b428af7e301`; deleted afterwards.

![ONT-12](../../img/ONT-12.png)

## Purpose

Change a custom namespace's prefix or IRI.

## Regions

Back link "Custom Namespaces"; header (prefix, id chip); card "Edit Custom Namespace"; action card.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| ONT-12.E01 | top | link | ← Custom Namespaces | navigate | — | ONT-10 route |
| ONT-12.E02 | form | text input `prefix` | Prefix * | required, ≤ 255 | — | — |
| ONT-12.E03 | form | text input `uri` | URI | optional in the form; backend requires an http(s) URL | — | — |
| ONT-12.E04 | actions | submit button | Update | saves; toast | `PATCH /ontology/namespaces_custom/{id}` → 200 / 422 | — |
| ONT-12.E05 | actions | link | Cancel | navigate | — | ONT-10 route |

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/ONT-12.png` | `zzcapture`, `http://example.com/zzcapture#` |
| invalid-uri | `img/ONT-12-invalid-uri.png` | URI "not a uri" → `PATCH` 422, toast "Request failed with status code 422"; the backend wraps every update error as 422 (`routes.py:187-190`) |

## Observations

- Not reachable: an orphan route.
- Editing the custom namespace does not change projects that already copied it; only their next
  discovery does, and only for syncable namespaces (`namespaces.py:46`).
- React reports a change in hook order on this page (hooks after `if (!router.isReady) return`,
  `edit.js:22-30`).

## Check

Check: 33 interactive nodes = 5 page + 28 shell.

Default capture: 33 interactive nodes = 5 page nodes (E01–E05), all matched, + 28 shell nodes
(SHELL-01).
