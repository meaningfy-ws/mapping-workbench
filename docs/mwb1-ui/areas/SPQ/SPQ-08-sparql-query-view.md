# SPQ-08 View SPARQL query (file resource) — shows the suite

| | |
|---|---|
| Route | `/app/sparql-test-suites/[id]/resource-manager/[fid]/view` (`id` = suite, `fid` = query) |
| Reached from | no link in the UI (nothing navigates to `resource_manager.view`); by URL only |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/sparql-test-suites/[id]/resource-manager/[fid]/view.js:27@6cb1672c` |
| Images | `img/SPQ-08.png` |
| Capture | [`captures/SPQ-08.json`](../../captures/SPQ-08.json) |

![SPQ-08](../../img/SPQ-08.png)

## Purpose

Meant as a read-only view of one query. As built it is a copy of SPQ-04: it loads the **suite**
(`sparqlTestSuitesApi`, `view.js:13`) by `id` and ignores `fid` (`view.js:31`), so it shows the
suite's title and description, not the query.

## Regions

As SPQ-04: back link, header (suite title `cm_assertions` + suite id chip), tab "Details", card
"Basic Details", Edit / Delete.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| SPQ-08.E01 | Header | link | ← SPARQL Test Suites | navigate | — | SPQ-01 |
| SPQ-08.E02 | Tabs | tab | Details | only tab | — | — |
| SPQ-08.E03 | Actions | button | Edit | opens the **suite** editor | — | SPQ-03 |
| SPQ-08.E04 | Actions | button | Delete | deletes the **whole suite** with all its queries, no confirmation | `DELETE /sparql_test_suites/{id}` | SPQ-01 |

Not acted on: E04 on `cm_assertions` (it would delete all 917 queries). The behaviour is the one
captured on SPQ-04/deleted.

Check: 32 interactive nodes = 4 page + 28 shell.

Detail (phase 3): 32 interactive nodes: 4 page nodes, all matched; 28 shell nodes.

## States

| State | Image | Notes |
|---|---|---|
| default | `img/SPQ-08.png` | with the query id of BT-201-Contract-Language in the URL, the page shows suite `cm_assertions` (id `6b140ba6…df5b`) |

API calls: `GET /sparql_test_suites/{id}` only; the query (`fid`) is never fetched.

## Observations

- Wrong entity shown, and a "Delete" that a user on a "query view" would read as "delete this query"
  deletes the suite (FIND-079). The page is unreachable from the UI, which limits the damage.
