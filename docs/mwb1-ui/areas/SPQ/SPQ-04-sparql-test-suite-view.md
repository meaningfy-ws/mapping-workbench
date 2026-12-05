# SPQ-04 View SPARQL test suite

| | |
|---|---|
| Route | `/app/sparql-test-suites/[id]/view` (`id` = suite id) |
| Reached from | no link in the UI (the "View" action of the row menu is defined but not rendered, `list-file-collection-actions.js:25`); by URL only |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/sparql-test-suites/[id]/view.js:29@6cb1672c`; details `mapping_workbench/frontend/src/sections/app/file-manager/file-collection-basic-details.js:19@6cb1672c` |
| Images | `img/SPQ-04.png` (`cm_assertions`), `img/SPQ-04-zz.png`, `img/SPQ-04-deleted.png` |
| Capture | [`captures/SPQ-04.json`](../../captures/SPQ-04.json), `-zz`, `-deleted` |

![SPQ-04](../../img/SPQ-04.png)

## Purpose

Read-only summary of a suite (title, description) with Edit and Delete. It shows nothing about the
suite's queries, type or packages.

## Regions

1. **Back link** "SPARQL Test Suites", **header**: title (h4), id chip.
2. **Tabs**: a single tab "Details".
3. **Card "Basic Details"**: Title, Description.
4. **Action card**: Edit, Delete.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| SPQ-04.E01 | Header | link | ← SPARQL Test Suites | navigate | — | SPQ-01 |
| SPQ-04.E02 | Tabs | tab | Details | the only tab | — | — |
| SPQ-04.E03 | Actions | button | Edit | navigate | — | SPQ-03 |
| SPQ-04.E04 | Actions | button | Delete | **deletes the suite at once, no confirmation** (`file-collection-basic-details.js:59`), with all its queries and package links; then navigates to the list | `DELETE /sparql_test_suites/{id}` | SPQ-01 |

Check: 32 interactive nodes = 4 page + 28 shell.

Detail (phase 3): 32 interactive nodes: 4 page nodes (E01–E04), all matched; 28 shell nodes.

## States

| State | Image | Notes |
|---|---|---|
| default | `img/SPQ-04.png` | `cm_assertions`, empty description |
| zz | `img/SPQ-04-zz.png` | `ZZ capture SPARQL suite` with its edited description |
| deleted | `img/SPQ-04-deleted.png` | after E04 on the ZZ suite: `DELETE` 200, back on SPQ-01 with only `cm_assertions`; no toast, no confirm |

## Observations

- Delete without confirmation (FIND-076); the same button exists on SPQ-08, where it deletes the
  suite, not the query.
- The "Edit" button is `type="submit"` outside a form (cosmetic).
