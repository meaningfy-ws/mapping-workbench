# ONT-07 Create namespace

| | |
|---|---|
| Route | `/app/ontology-namespaces/create` |
| Reached from | no link in the UI (URL only); ONT-06 has "Add" only for custom namespaces |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/ontology-namespaces/create.js:17@6cb1672c`; form `sections/app/ontology-namespace/edit-form.js:24@6cb1672c`; backend `ontology/entrypoints/api/routes.py:74@6cb1672c`, `ontology/services/api_for_namespaces.py:34@6cb1672c` |
| Images | [`img/ONT-07.png`](../../img/ONT-07.png), `ONT-07-empty-submit.png`, `ONT-07-created.png` |
| Capture | [`captures/ONT-07.json`](../../captures/ONT-07.json) and one per state |

![ONT-07](../../img/ONT-07.png)

## Purpose

Add a prefix → IRI pair to the current project's namespaces.

## Regions

Back link "Ontology Namespaces"; card "Create Ontology Namespace"; action card.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| ONT-07.E01 | top | link | ← Ontology Namespaces | navigate | — | ONT-06 |
| ONT-07.E02 | form | text input `prefix` | Prefix * | required, ≤ 255 (`edit-form.js:38-44`) | — | — |
| ONT-07.E03 | form | text input `uri` | URI | optional, ≤ 2048; not checked to be an IRI | — | — |
| ONT-07.E04 | form | switch (in a menu item) | Syncable | `is_syncable`; **off by default** (see Observations) | — | — |
| ONT-07.E05 | actions | submit button | Create | posts with the session project; toast "Ontology Namespace created"; goes to ONT-06 | `POST /ontology/namespaces` `{prefix, uri, is_syncable, project}` → 201 | ONT-06 (`edit-form.js:62-65`) |
| ONT-07.E06 | actions | link | Cancel | navigate | — | ONT-06 |

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/ONT-07.png` | empty form, Syncable off |
| empty-submit | `img/ONT-07-empty-submit.png` | browser "Please fill out this field." on Prefix |
| created | `img/ONT-07-created.png` | `zzcapture` / `http://example.com/zzcapture#` created (201), toast; the redirect to ONT-06 was still loading |

## Observations

- Syncable is meant to default to on (`is_syncable: item.is_syncable !== null ? item.is_syncable :
  true`, `edit-form.js:33`), but on create `item.is_syncable` is `undefined`, which is not `null`,
  so the switch starts off and the record is saved with `is_syncable: false` (checked on the ZZ
  record). The backend default is `true` (`ontology/models/namespace.py:21`).
- The form does not check uniqueness; a duplicate prefix in the project hits the unique index
  (`namespace.py:49-57`) and the backend raises `DuplicateKeyException`
  (`api_for_namespaces.py:41-42`); the UI would show the generic error toast (not tried).
- The ZZ namespace was deleted afterwards from ONT-06.

## Check

Check: 35 interactive nodes = 7 page + 28 shell.

Default capture: 35 interactive nodes = 7 page nodes (E01, E02, E03, E04 as menu item + checkbox,
E05, E06), all matched, + 28 shell nodes (SHELL-01).
