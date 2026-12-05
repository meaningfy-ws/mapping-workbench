# ONT-08 Edit namespace

| | |
|---|---|
| Route | `/app/ontology-namespaces/[id]/edit` |
| Reached from | ONT-06.E11 row menu "Edit"; ONT-09.E03 "Edit" |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/ontology-namespaces/[id]/edit.js:21@6cb1672c`; form `sections/app/ontology-namespace/edit-form.js:24@6cb1672c`; backend `ontology/entrypoints/api/routes.py:102@6cb1672c` |
| Images | [`img/ONT-08.png`](../../img/ONT-08.png), `ONT-08-updated.png` |
| Capture | [`captures/ONT-08.json`](../../captures/ONT-08.json), `ONT-08-updated.json` |

Captured on the ZZ namespace `6b141832eb687b428af7e302` (`zzcapture`); no real namespace was
edited.

![ONT-08](../../img/ONT-08.png)

## Purpose

Change a namespace's prefix, IRI, or whether discovery may overwrite it (Syncable).

## Regions

Back link; header (prefix as title, id chip); card "Edit Ontology Namespace"; action card.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| ONT-08.E01 | top | link | ← Ontology Namespaces | navigate | — | ONT-06 |
| ONT-08.E02 | form | text input `prefix` | Prefix * | required, ≤ 255 | — | — |
| ONT-08.E03 | form | text input `uri` | URI | ≤ 2048 | — | — |
| ONT-08.E04 | form | switch (in a menu item) | Syncable | `is_syncable` | — | — |
| ONT-08.E05 | actions | submit button | Update | saves; toast "Ontology Namespace updated"; the form takes the response | `PATCH /ontology/namespaces/{id}` → 200 | — |
| ONT-08.E06 | actions | link | Cancel | navigate | — | ONT-06 |

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/ONT-08.png` | `zzcapture`, `http://example.com/zzcapture#`, Syncable off |
| updated | `img/ONT-08-updated.png` | Syncable switched on and saved; `PATCH` 200 |

## Observations

- Editing a namespace does not update the terms' short forms; they are recomputed only by the next
  discovery (`terms.py:122-125`). CM rules and SPARQL generation read the namespace table directly,
  so an edit takes effect there at once.
- Turning Syncable off protects a hand-set IRI from discovery (`namespaces.py:46`); nothing on the
  page says so.

## Check

Check: 35 interactive nodes = 7 page + 28 shell.

Default capture: 35 interactive nodes = 7 page nodes (E01–E03, E04 as menu item + checkbox,
E05, E06), all matched, + 28 shell nodes (SHELL-01).
