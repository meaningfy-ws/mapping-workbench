# ONT-04 Edit ontology term

| | |
|---|---|
| Route | `/app/ontology-terms/[id]/edit` |
| Reached from | ONT-05.E03 "Edit" (ONT-05 itself has no link in the UI) |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/ontology-terms/[id]/edit.js:20@6cb1672c`; form `sections/app/ontology-term/edit-form.js:22@6cb1672c`; backend `ontology/entrypoints/api/routes.py:253@6cb1672c` |
| Images | [`img/ONT-04.png`](../../img/ONT-04.png), `ONT-04-updated.png` |
| Capture | [`captures/ONT-04.json`](../../captures/ONT-04.json), `ONT-04-updated.json` |

Captured on the ZZ term `6b141833eb687b428af7e303` (`http://example.com/zzcapture#Thing`), created
in ONT-03 and deleted afterwards; no real term was edited.

![ONT-04](../../img/ONT-04.png)

## Purpose

Change a term's IRI or type.

## Regions

Back link; header (title, id chip); card "Edit Ontology Term"; action card (Update, Cancel).

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| ONT-04.E01 | top | link | ← Ontology Terms | navigate | — | ONT-02 |
| ONT-04.E02 | form | text input `term` | Term * | required, ≤ 255 | — | — |
| ONT-04.E03 | form | select `type` | Type | blank, CLASS, PROPERTY | — | — |
| ONT-04.E04 | actions | submit button | Update | saves; toast "Ontology Term updated"; stays | `PATCH /ontology/terms/{id}` `{term, type, project}` → 200 | — |
| ONT-04.E05 | actions | link | Cancel | navigate | — | ONT-02 |

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/ONT-04.png` | the ZZ term, type CLASS; the header has no title, only the id chip |
| updated | `img/ONT-04-updated.png` | type changed to PROPERTY and saved; `PATCH` 200 |

## Observations

- The header title shows `item.prefix` (`edit.js:79`), a namespace field that terms do not have, so
  the title is empty (copied from the namespace page).
- Hooks are called after early returns (`edit.js:22-33`), the pattern React reports as a change in
  hook order on ONT-05 and ONT-12 (not reported in this capture).
- A rediscovery overwrites `short_term` and `type` of discovered terms (`terms.py:122-125`), so
  hand edits of discovered terms do not last.

## Check

Check: 34 interactive nodes = 6 page + 28 shell.

Default capture: 34 interactive nodes = 6 page nodes (E01, E02, E03 as combobox + hidden input,
E04, E05), all matched, + 28 shell nodes (SHELL-01).
