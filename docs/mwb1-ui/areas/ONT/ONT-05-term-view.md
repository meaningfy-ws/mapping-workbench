# ONT-05 View ontology term

| | |
|---|---|
| Route | `/app/ontology-terms/[id]/view` |
| Reached from | no link in the UI (URL only); ONT-02 rows have no View action |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/ontology-terms/[id]/view.js:27@6cb1672c`; details `sections/app/ontology-term/basic-details.js:15@6cb1672c`; backend `ontology/entrypoints/api/routes.py:267@6cb1672c`, `:277` (delete) |
| Images | [`img/ONT-05.png`](../../img/ONT-05.png) (real term `epo-not:ContractAmendment`, id `6b1415ca2e32ad1aeaf7dc16`), `ONT-05-zz.png`, `ONT-05-deleted.png` |
| Capture | [`captures/ONT-05.json`](../../captures/ONT-05.json), `ONT-05-zz.json`, `ONT-05-deleted.json` |

![ONT-05](../../img/ONT-05.png)

## Purpose

Show one term (short form, IRI, type) with Edit and Delete.

## Regions

Back link; header (title, id chip); "Details" tab; Details card (Short Term, Term, Type); Edit and
Delete text buttons.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| ONT-05.E01 | top | link | ← Ontology Terms | navigate | — | ONT-02 |
| ONT-05.E02 | tabs | tab | Details | the only tab | — | — |
| ONT-05.E03 | actions | button | Edit | navigate | — | ONT-04 (`basic-details.js:21`) |
| ONT-05.E04 | actions | button | Delete | deletes **at once, no confirmation**, then goes to the list | `DELETE /ontology/terms/{id}` → 200 | ONT-02 (`basic-details.js:30-37`) |

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/ONT-05.png` | real term: id chip, **empty** title, **empty** Short Term, Term and Type although `GET /ontology/terms/{id}` returned them (200) |
| zz | `img/ONT-05-zz.png` | the ZZ term: same empty card |
| deleted | `img/ONT-05-deleted.png` | after Delete on the ZZ term: ONT-02; `DELETE /ontology/terms/6b141833eb687b428af7e303` 200 |
| blank (first open) | — | the first capture of this route rendered nothing below the shell, with React's "change in the order of Hooks" warning (`view.js:59`); a later open rendered the card. Image overwritten by the re-capture. |

## Observations

- The page passes namespace fields to the term details: `prefix`, `uri`, `is_syncable`
  (`view.js:137-142`), while the details component reads `term`, `short_term`, `type`
  (`basic-details.js:15`); so every field is empty. The title shows `item.prefix` (`view.js:91`),
  also empty. The page was copied from the namespace view and not adapted.
- Hooks after early returns (`view.js:29-41`) cause the hook-order warning and the blank first
  render.
- Delete has no confirmation.

## Check

Check: 32 interactive nodes = 4 page + 28 shell.

Default capture: 32 interactive nodes = 4 page nodes (E01–E04), all matched, + 28 shell nodes
(SHELL-01).
