# SPQ-06 Create SPARQL query (file resource)

| | |
|---|---|
| Route | `/app/sparql-test-suites/[id]/resource-manager/create` (`id` = suite id) |
| Reached from | SPQ-05.E04 |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/sparql-test-suites/[id]/resource-manager/create.js:17@6cb1672c`; form `mapping_workbench/frontend/src/sections/app/file-manager/file-resource-edit-form.js:27@6cb1672c` (shared with SPQ-07, SHC-06/07, TDS, VMR) |
| Images | `img/SPQ-06.png`, `img/SPQ-06-empty-submit.png`, `img/SPQ-06-type-required.png`, `img/SPQ-06-created.png` |
| Capture | [`captures/SPQ-06.json`](../../captures/SPQ-06.json) and one per state |

![SPQ-06](../../img/SPQ-06.png)

## Purpose

Write a new SPARQL query by hand (or attach a file) and add it to the suite.

## Regions

1. **Back link** "SPARQL Test File Resources" (to SPQ-05).
2. **Card "Create SPARQL Test File Resource"**: Title, Type, Description, Path, Filename, Format,
   Content (CodeMirror editor with SPARQL highlighting), "Upload File".
3. **Action card**: Create, Cancel.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| SPQ-06.E01 | Header | link | ← SPARQL Test File Resources | navigate | — | SPQ-05 |
| SPQ-06.E02 | Form | text field | Title * | Yup string, max 255, required (`file-resource-edit-form.js:65`) | — | — |
| SPQ-06.E03 | Form | select | Type * | blank / CM Assertion / Integration Test / Other; HTML-required (browser bubble), no Yup rule; starts **blank** although the API default type is Integration Test | — | — |
| SPQ-06.E04 | Form | text area | Description | max 2048 | — | — |
| SPQ-06.E05 | Form | text area | Path | one path segment per line; sent as a comma-joined string (`file-resource-edit-form.js:82`) | — | — |
| SPQ-06.E06 | Form | text field | Filename | free text, no check | — | — |
| SPQ-06.E07 | Form | select | Format * | `RQ` only (preset); Yup required | — | — |
| SPQ-06.E08 | Form | code editor | Content | CodeMirror, language from Format; saved as `content` | — | — |
| SPQ-06.E09 | Form | file button | Upload File | picks a file; it is sent with the form as `file` (the editor is not filled from it) | — | — |
| SPQ-06.E10 | Actions | submit button | Create | creates the query in this suite; toast "SPARQL Test File Resource Created"; navigates to the list | `POST /sparql_test_suites/{id}/file_resources` (multipart) | SPQ-05 (`?fid=<new id>`) |
| SPQ-06.E11 | Actions | link button | Cancel | navigates to the **suite list**, not back to the resource manager (`file-resource-edit-form.js:313`) | — | SPQ-01 |

Check: 41 interactive nodes = 13 page + 28 shell.

Detail (phase 3): 41 interactive nodes: 13 page nodes (E01–E11, plus the hidden inputs of the two
selects), all matched; 28 shell nodes. The CodeMirror editor (E08) is a contenteditable and is not
counted by the capture.

## States

| State | Image | Notes |
|---|---|---|
| default | `img/SPQ-06.png` | empty form, Format RQ |
| empty-submit | `img/SPQ-06-empty-submit.png` | browser bubble on Title |
| type-required | `img/SPQ-06-type-required.png` | Title filled, Type blank: browser bubble on Type; no request |
| created | `img/SPQ-06-created.png` | "ZZ capture query", Integration Test, filename `zz_capture.rq`, content `PREFIX epo: … ASK WHERE { ?s a epo:Notice }`: `POST` 201, list with one card |

Stored record (Mongo, `sparql_test_file_resources`): `content` = the editor text, **`query` = null**,
`cm_rule` = null, `identifier` = null, `path` = [] (see SPQ-07 for why `query` matters).

## Observations

- A query created here has no `query` value, and the SPARQL validator runs `query`, not `content`
  (`backend/package_validator/adapters/sparql_validator.py:61`); it also reads
  `cm_rule.sdk_element_title` before its try block (`:43`), which fails when `cm_rule` is null. From
  the code, a hand-made query in a suite linked to a package would therefore either error or break
  SPARQL validation of that package (FIND-077; not run here, processing was off limits).
- The form does not parse or check the SPARQL text.
