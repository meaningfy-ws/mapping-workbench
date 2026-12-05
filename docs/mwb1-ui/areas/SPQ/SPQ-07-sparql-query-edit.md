# SPQ-07 Edit SPARQL query (file resource)

| | |
|---|---|
| Route | `/app/sparql-test-suites/[id]/resource-manager/[fid]/edit` (`id` = suite, `fid` = query) |
| Reached from | SPQ-05.E07, SPQ-05.E09b; SPQ-01.E17 (Edit in an expanded row) |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/sparql-test-suites/[id]/resource-manager/[fid]/edit.js:47@6cb1672c`; form `mapping_workbench/frontend/src/sections/app/file-manager/file-resource-edit-form.js:27@6cb1672c`; model `mapping_workbench/backend/sparql_test_suite/models/entity.py:118@6cb1672c` |
| Images | `img/SPQ-07.png` (imported CM assertion), `img/SPQ-07-zz.png`, `img/SPQ-07-updated.png` |
| Capture | [`captures/SPQ-07.json`](../../captures/SPQ-07.json), `-zz`, `-updated` |

![SPQ-07](../../img/SPQ-07.png)

## Purpose

Read and change one query: its metadata and its SPARQL text.

## Regions

1. **Back link** "SPARQL Test File Resources" (to SPQ-05); **header**: query title (h4), id chip.
2. **Card "Edit SPARQL Test File Resource"**: the fields of SPQ-06, filled.
3. **Action card**: Update, Cancel.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| SPQ-07.E01 | Header | link | ← SPARQL Test File Resources | navigate | — | SPQ-05 |
| SPQ-07.E02 | Form | text field | Title * | as SPQ-06.E02 | — | — |
| SPQ-07.E03 | Form | select | Type * | as SPQ-06.E03 | — | — |
| SPQ-07.E04 | Form | text area | Description | as SPQ-06.E04 | — | — |
| SPQ-07.E05 | Form | text area | Path | as SPQ-06.E05 | — | — |
| SPQ-07.E06 | Form | text field | Filename | as SPQ-06.E06 | — | — |
| SPQ-07.E07 | Form | select | Format * | as SPQ-06.E07 | — | — |
| SPQ-07.E08 | Form | code editor | Content | shows and edits the stored **`content`** field | — | — |
| SPQ-07.E09 | Form | file button | Upload File | as SPQ-06.E09 | — | — |
| SPQ-07.E10 | Actions | submit button | Update | saves, toast "SPARQL Test File Resource Updated", then a **full page reload** (`file-resource-edit-form.js:106`) | `PATCH /sparql_test_suites/file_resources/{fid}` (multipart) | SPQ-07 |
| SPQ-07.E11 | Actions | link button | Cancel | navigates to the suite list, not to SPQ-05 | — | SPQ-01 |

Check: 41 interactive nodes = 13 page + 28 shell.

Detail (phase 3): 41 interactive nodes: 13 page nodes (E01–E11 plus two hidden select inputs), all
matched; 28 shell nodes. The editor (E08) is not counted by the capture.

## States

| State | Image | Notes |
|---|---|---|
| default | `img/SPQ-07.png` | imported query `cm_assertion_687951ec99ab38485f726a67.rq` (BT-201-Contract-Language): Type CM Assertion, Path `cm_assertions`, Format RQ, content = an ASK query with `#title/#description/#xpath` comments and three `PREFIX` lines |
| zz | `img/SPQ-07-zz.png` | the ZZ query |
| updated | `img/SPQ-07-updated.png` | after Update of the ZZ description: `PATCH` 200, page reloaded with the new value |

## Which text the screen shows: `content`, not `query`

A SPARQL query record (`SPARQLTestFileResource`, `backend/sparql_test_suite/models/entity.py:118`)
has two text fields and a link to its CM rule:

| field | what it holds | shown on SPQ-07 |
|---|---|---|
| `content` | the query text of the file (here: the imported ASK query) | **yes**, in the Content editor |
| `query` | the text the SPARQL validator actually runs (`adapters/sparql_validator.py:61`); set by CM-assertion generation to a `SELECT *` variant | **no**, on no screen of SPQ |
| `cm_rule` | a copy of the CM rule's source element: `sdk_element_id`, `sdk_element_title`, `sdk_element_xpath`, `xpath_condition` (`entity.py:39`) — not a reference to the CM rule document | **no** |

How the link to the CM rule works: the query carries `cm_rule` (copied source-element data), and the
CM rule points back with `sparql_assertions = [link to the query]`
(`backend/package_validator/services/sparql_cm_assertions.py:258`). On generation the query's
`identifier` is `<sdk element id>-<cm rule id>`. None of this is visible here: the only trace in the
UI is the `#title:` comment line inside `content` and the file name `cm_assertion_<cm rule id>.rq`.

State of the local data: the 917 imported queries have `content` set, **`query` = null**,
`identifier` = null, and `cm_rule` filled (with `sdk_element_id` null); no CM rule has
`sparql_assertions` set yet.

The `PREFIX x: <^>` issue: package processing does not touch these stored records. It regenerates
the CM assertions inside the package **state** (a snapshot) from the CM rules
(`sparql_cm_assertions.py:283`, called from `backend/package_processor/services/mapping_package_processor.py:92`),
writing `PREFIX <p>: <^>` for every prefix not found among the project's namespaces
(`sparql_cm_assertions.py:50`), and the validator runs that state's `query`. So **SPQ-07 shows the
stored `content` (the imported query), never the regenerated text that validation runs**. With
terms/namespaces still empty, every regenerated query gets `<^>` prefixes and errors, while the
editor here shows a clean imported query. A second path, the "generate CM assertions" task
(`generate_and_save_cm_assertions_queries`, `sparql_cm_assertions.py:143`), does rewrite the stored
records: it deletes the suite's queries and recreates them with `content` = generated ASK and
`query` = generated SELECT; on that path `query` is only set on create, an update changes `content`
alone (`:251`). Edits made in SPQ-07 to a `cm_assertions` query are therefore either ignored by
processing (state regeneration) or lost (task regeneration).

## Observations

- `query` and `cm_rule` are not editable or visible anywhere; editing `content` has no effect on
  what validation runs for CM assertions (FIND-078).
- The imported data declares `epo-con:` with the same IRI as `epo:`
  (`http://data.europa.eu/a4g/ontology#`), seen in the default image; that comes from the imported
  package, not from the UI.
- Path is shown as a text area with one segment per line (`cm_assertions`).
