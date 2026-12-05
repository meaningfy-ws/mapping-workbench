# PKG-07 Mapping package state: details and validation reports

| | |
|---|---|
| Route | `/app/mapping-packages/[id]/states/[sid]/view` (`id` = package, `sid` = state); query `tab` = `details` \| `xpath` \| `sparql` \| `shacl`, `packageid` = test data suite (suite report), `datasetid` = test data file (file report) |
| Reached from | PKG-01.E15 (View Last State), PKG-04.E15 (state row View) |
| Roles | any logged-in user; adding or deleting comments needs the admin role (API) |
| Source | page `mapping_workbench/frontend/src/pages/app/mapping-packages/[id]/states/[sid]/view.js:45@6cb1672c`; details `mapping_workbench/frontend/src/sections/app/mapping-package/state/state-details.js:28@6cb1672c`; XPath `mapping_workbench/frontend/src/sections/app/xpath-validation-report/xpath_validation_report_view.js:11@6cb1672c` (table `list-table.js:36`, file table `list-table-file.js:35`, filter `utils.js:10`, elements dialog `xpath-elements.js:12`); SPARQL `mapping_workbench/frontend/src/sections/app/sparql-validation-report/sparql_validation_report_view.js:12@6cb1672c` (table `list-table.js:35`, file table `list-table-file.js:35`, summary `result-summary-coverage.js:10`, switch `result-filters.js:7`); SHACL `mapping_workbench/frontend/src/sections/app/shacl-validation-report/shacl_validation_report_view.js:11@6cb1672c` (table `list-table.js:28`, file table `list-table-file.js:22`, file summary `result-table.js:14`); shared `mapping_workbench/frontend/src/sections/app/mapping-package/state/utils.js:173@6cb1672c` (result filter, file navigation `:217`, notices dialog `:252`, copy and go-to menus `:279`, `:321`, result cell `:373`), test set tree `state/file-list.js:20`, comments `state/components/vcomment-view.js:16`, `vcomment.js:120`, export `state/export-button.js:6`; cache `mapping_workbench/frontend/src/api/mapping-packages/states/index.js:37@6cb1672c`; API `mapping_workbench/backend/package_validator/entrypoints/api/routes.py:38@6cb1672c` |
| Images | `img/PKG-07.png` (run 3 state, Details), `img/PKG-07-run4.png` (run 4 state) and the states below |
| Capture | `captures/PKG-07.json` and one per state |

![PKG-07](../../img/PKG-07.png)

## Purpose

Read the result of one processing run: how many source XPaths the test data covers (**XPath
coverage**), whether the transformed RDF answers the CM-rule SPARQL assertions (**SPARQL
correctness**), and whether it conforms to the SHACL shapes (**SHACL compliance**) — for the whole
package, for one test data suite, or for one test data file — and comment on single results.

## Where the reports live

The state record shown in PKG-04 (collection `mapping_package_states`, model
`MappingPackageStateGate`, `mapping_workbench/backend/mapping_package/models/entity.py:144@6cb1672c`)
holds only metadata (title, description, versions, subtypes, package id, project, created). It has
**no `validation` field**. The full state — the package's resources as processed, every transformed
file, and all validation results — is the model `MappingPackageState` (`entity.py:98`), serialised to
JSON and stored as **one GridFS file in `fs.files` / `fs.chunks` whose `_id` is the state id**
(`mapping_workbench/backend/state_manager/services/object_state_manager.py:11@6cb1672c`; saved at the
end of processing, `mapping_workbench/backend/package_processor/services/mapping_package_processor.py:107@6cb1672c`).
Inside it the results sit at three levels: `validation.{xpath, sparql, shacl}` (package),
`test_data_suites[].validation` (suite) and `test_data_suites[].test_data_states[].validation` (file).

Every report request loads and parses the **whole** GridFS file and returns one slice
(`get_specific_mapping_package_state`, `mapping_workbench/backend/mapping_package/services/data.py:43@6cb1672c`);
the navigation tree is computed on each call (`generate_validation_reports_tree`,
`mapping_workbench/backend/package_validator/services/mapping_package_validator.py:66@6cb1672c`).
Here the file is 73 MB; measured on the idle backend: tree 31 s (16 KB), XPath 28 s (81 MB), SPARQL
summary 164 MB. The browser keeps every slice it received in IndexedDB
(`mapping-workbench-cache` / `validation_reports`, key `<sid>.<path>`, toast "Caching data… / Data
cached."), so a second visit is fast; PKG-01.E04 clears that cache.

GridFS files with no state (the failed runs of 13:37 and 15:40, FIND-029): the UI lists states from
`mapping_package_states` only, so they **appear nowhere** — not in PKG-04, not in PKG-01's last state.

## Regions

1. **Header**: back link "Mapping Packages" / "States".
2. **Tabs**: Details, Coverage (XPath), Correctness (SPARQL), Compliance (SHACL) — in the URL (`?tab=`); the report tabs stay disabled until their data and the tree have loaded.
3. **Details tab**: state card (state id, title, mapping/ontology version, SDK version, subtypes) and three summary cards.
4. **Report tabs** (each): summary card (+ Export State), **Test Set Summary** tree (suites ▸ files), **Assertions** card with a filter and the result table. Three levels: package (no `packageid`), suite (`packageid`), file (`packageid` + `datasetid`).
5. **Dialogs**: notices list, comments, found XPath elements, XPath condition.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| PKG-07.E01 | header | link | ← Mapping Packages | navigate | — | PKG-01 |
| PKG-07.E02 | header | link | States | navigate to the package view, which opens on its Details tab (not States) | — | PKG-04 |
| PKG-07.E03 | tabs | tabs `#details_reports_tab`, `#xpath_reports_tab`, `#sparql_reports_tab`, `#shacl_reports_tab` | Details / Coverage (XPath) / Correctness (SPARQL) / Compliance (SHACL) | `router.push(?tab=…)`; a report tab is disabled while its data or the tree is missing or empty | on page load, in parallel: GET `/mapping_packages/state/{sid}` (API-MAPPING-PACKAGES-08), `/package_validator/validation_reports_tree/state/{sid}` (API-PACKAGE-VALIDATOR-11), `/xpath/state/{sid}` (-02), `/sparql/state/{sid}` (-05), `/shacl/state/{sid}` (-08) — each skipped when cached | tab states below |
| PKG-07.E04 | tabs | scroll arrows | ‹ › | scroll the tab strip (MUI scrollable tabs; shown once loaded, not focusable) | — | — |
| PKG-07.E05 | Details, XPath card | text button | See more | opens the XPath tab. Card "Result summary / Coverage (XPath)": Mapping suite identifier, "XPATHs covered n/%" and "XPATHs not covered n/%" bars | — | `?tab=xpath` |
| PKG-07.E06 | Details, SPARQL card | text button | See more | opens the SPARQL tab. Card "Coverage (SPARQL)": donut over valid, unverifiable, warning, invalid, error, unknown | — | `?tab=sparql` |
| PKG-07.E07 | Details, SHACL card | text button | See more | opens the SHACL tab. Card "Coverage (SHACL)": donut over info, valid, violation, warning | — | `?tab=shacl` |
| PKG-07.E08 | report summary card | button | Export State ("Exporting..." while busy) | downloads `<identifier>_<sid>.zip` of this state | GET `/package_exporter/export_specific_package_state?project_id&package_id&state_id` (API-PACKAGE-EXPORTER-02) | file download (not clicked: 73 MB state) |
| PKG-07.E09 | Test Set Summary | tree item (folder) | suite title, e.g. `sdk_examples_pin-1.13` | opens the suite-level report of the current tab; expands the suite's files | GET `/package_validator/{xpath\|sparql\|shacl}/state/{sid}/suite/{suite}` (-03, -06, -09) | `?packageid=` — `img/PKG-07-xpath-suite.png` |
| PKG-07.E10 | Test Set Summary | tree item (file) | file title, e.g. `pin-buyer_24_published.xml` | opens the file-level report | GET `…/state/{sid}/suite/{suite}/test/{file}` (-04, -07, -10) | `?datasetid=` — `img/PKG-07-xpath-file.png` |
| PKG-07.E11 | Test Set Summary, file | icon button + menu | (clipboard) "Copy options..." | Copy Full Path (`suite/file`), Copy Folder Name, Copy File Name | — | clipboard |
| PKG-07.E12 | Test Set Summary, file | icon button | "Go to file resources" | opens the test data file in the test data screens | — | TDS-07 |
| PKG-07.E13 | Test Set Summary | icon button | "Return to summary" (only at suite/file level) | back to the package-level report | — | `?tab=` only |
| PKG-07.E14 | XPath, Assertions | radio group | All n / Covered n / Uncovered n | client-side filter on `is_covered` | — | `img/PKG-07-xpath-uncovered.png` |
| PKG-07.E15 | XPath table header | sort header (icon) | (comments) | sort by number of comments; default sort is comments desc, then Notices desc | — | — |
| PKG-07.E16 | XPath table header | sort + filter header | Field · XPath | click sorts; the funnel opens a popover with a text field ("contains" filter on `sdk_element_id` / `sdk_element_xpath`) | — | `img/PKG-07-xpath-field-filter.png`, `img/PKG-07-xpath-lotawardcriteria.png` |
| PKG-07.E17 | XPath table header | sort header | Notices · Found | sort by number of files with a match / by covered | — | — |
| PKG-07.E18 | XPath row | icon button | (comments; badge with count) | opens "Validation Comments" for this row (E30–E33) | GET `/package_validator/{sid}/{vid}/validation_comments?project_id` (-12); on table load POST `…/{sid}/validation_comments/exists` (-15) | `img/PKG-07-xpath-comments.png` |
| PKG-07.E19 | XPath row | icon button | `<>` "Found XPath Elements" | dialog listing, per test data file, the matched XPaths and their XML fragments | — | — |
| PKG-07.E20 | XPath row | count button | Notices (e.g. 168) | dialog titled with the field id, one line per test data file where the element was found (E26–E29); disabled at 0 | — | `img/PKG-07-xpath-notices.png` |
| PKG-07.E21 | XPath row | display | XPath Condition | each of the rule's conditions in a box, **green border = met in at least one file, red = not met**; `-` = no condition. Not clickable | — | — |
| PKG-07.E22 | XPath file table | table | Field, XPath (with copy button and `<>`), XPath Condition, Found | the same per one file, no Notices column | — | `img/PKG-07-xpath-file.png` |
| PKG-07.E23 | SPARQL summary | switch | show matched XPaths only | keeps, in every result, only files where the rule's XPath matched; remembered in the browser session (`api/mapping-packages/reports/sparql/filters.js`) | — | — |
| PKG-07.E24 | SPARQL, Assertions | radio group | All 917 / Valid / Unverifiable / Warning / Invalid / Error / Unknown | client-side: keep queries with at least one result of that kind; enables sorting by Result | — | `img/PKG-07-sparql-error.png` |
| PKG-07.E25 | SPARQL table header | sort + filter headers | (comments) · Field · XPath Condition · Query · Result | filters as E16 on title, condition text, query text; Result sortable only with a result filter | — | — |
| PKG-07.E26 | notices dialog | links | suite / file | open the suite or file report of the current tab | as E09/E10 | — |
| PKG-07.E27 | notices dialog | icon button + menu | (clipboard) | as E11 | — | — |
| PKG-07.E28 | notices dialog | icon button + menu | (open) "Go To options..." | Go To Test Suite Report, Go To Test Data Report, Go To File Resource (new window, TDS-07) | — | — |
| PKG-07.E29 | notices dialog | button | Close | closes | — | — |
| PKG-07.E30 | comments dialog | text area | Add new Comment ... * | Yup required "Comment is required!" | — | — |
| PKG-07.E31 | comments dialog | radio group | Priority: High / Normal / Low (default Normal) | — | — | — |
| PKG-07.E32 | comments dialog | button | Add | saves the comment on this result's `validation_element_id` for the project, marked with this state; list reloads (not pressed: shared data) | POST `/package_validator/{sid}/{vid}/validation_comments?project_id` (-13, admin only) | — |
| PKG-07.E33 | comments dialog | icon buttons | × "Close Comments"; per comment "Delete Comment" (with confirmation) | close; delete | DELETE `/package_validator/validation_comments/{id}` (-14, admin only) | — |
| PKG-07.E34 | SPARQL row | text button + icon | XQuery ✓/✗ | dialog "XPath Condition for "<field>"" with the condition and "At least one Test Data meets this XPath Condition" or the opposite | — | `img/PKG-07-sparql-xquery.png` |
| PKG-07.E35 | SPARQL row | display | Query | the query **as validated in this state** (regenerated CM assertion, with its `PREFIX` lines), highlighted | — | — |
| PKG-07.E36 | SPARQL row | chips | count + result (valid, unverifiable, warning, invalid, error, unknown) | each chip opens the notices dialog (E26–E29) for the files with that result | — | — |
| PKG-07.E37 | SPARQL file table | table | Field, XPath Condition (box + copy + `<>`), Query, Result | per file: one result chip and "Fields covered", "XPath condition fulfilled", "Query result" (with the SELECT results behind `<>`) | — | `img/PKG-07-sparql-file.png` |
| PKG-07.E38 | SHACL, Assertions | radio group | All 43 / Info / Valid / Violation / Warning | client-side filter, as E24 | — | `img/PKG-07-shacl-violation.png` |
| PKG-07.E39 | SHACL table header | sort + filter headers | (comments) · Test Suite · Constraint Type · Result Path · Result | as E25 | — | — |
| PKG-07.E40 | SHACL row | chips | count + result | opens the notices dialog for those files | — | — |
| PKG-07.E41 | SHACL file view | tables | summary Title / Conforms / Error; results Focus Node, Message, Result Path, Result Severity, Constraint Type (each sort + filter) | per file | — | `img/PKG-07-shacl-file.png` |
| PKG-07.E42 | all tables | select + buttons | rows per page, pages | client-side paging | — | — |

Check: 37 interactive nodes = 9 page + 28 shell.

Detail (phase 3): the default (Details) capture has 9 page nodes, all matched: E01, E02, E03 (4
tabs), E05, E06, E07. The pie charts only have hover tooltips. Each report state is counted in its
own capture (XPath 137, SPARQL 104, SHACL 82 nodes on page 1).

## States

| State | Image | Notes |
|---|---|---|
| loading | `img/PKG-07-loading.png` | run 3 state, header card filled from `mapping_packages/state/{sid}`, the three summary cards spinning, tabs disabled; "Data cached." toast for the small call |
| Details, run 3 (16:15) | `img/PKG-07.png` | XPath 988 / 96.11 % covered, 40 / 3.89 % not; SPARQL donut mostly unverifiable; SHACL 100 % violation |
| XPath, package level | `img/PKG-07-xpath.png` | 1028 rows (one per source element, grouped over 1226 rules); conditions boxed green/red |
| XPath, Uncovered | `img/PKG-07-xpath-uncovered.png` | 40 rows, all Notices 0, Found ✗ |
| XPath, Field filter popover | `img/PKG-07-xpath-field-filter.png` | run 4 state (XPath report identical to run 3) |
| XPath, ND-LotAwardCriteria | `img/PKG-07-xpath-lotawardcriteria.png` | FIND-134 rule, see below |
| XPath, notices dialog | `img/PKG-07-xpath-notices.png` | one line per file: suite / file links, copy, go-to |
| XPath, comments dialog | `img/PKG-07-xpath-comments.png` | empty list, form (not submitted) |
| XPath, suite level | `img/PKG-07-xpath-suite.png` | `sdk_examples_pin-1.13` |
| XPath, file level | `img/PKG-07-xpath-file.png` | `pin-buyer_24_published.xml`: 78 / 7.59 % covered |
| SPARQL, package level, run 3 | `img/PKG-07-sparql.png` | 917 queries; donut: valid 31 000, unverifiable 108 984, warning 11 683, invalid 205, **error 2 184**, unknown 0 |
| SPARQL, Error filter, run 3 | `img/PKG-07-sparql-error.png` | **13 queries**, each "168 error", each with `PREFIX epo-con: <^>` visible in the Query column (13 × 168 files = 2 184) |
| SPARQL, XQuery dialog | `img/PKG-07-sparql-xquery.png` | condition of an ND-Root rule, "At least one Test Data meets this XPath Condition" |
| SPARQL, suite level | `img/PKG-07-sparql-suite.png` | |
| SPARQL, file level | `img/PKG-07-sparql-file.png` | per-query result with Fields covered / XPath condition fulfilled / Query result |
| SHACL, package level | `img/PKG-07-shacl.png` | 43 result rows (suite `epo`), 1 084 violations, nothing else |
| SHACL, Violation filter | `img/PKG-07-shacl-violation.png` | same 43 rows |
| SHACL, suite level | `img/PKG-07-shacl-suite.png` | |
| SHACL, file level | `img/PKG-07-shacl-file.png` | `epo` conforms false; 4 violations with focus node, message, path, severity, constraint |
| Details, run 4 (16:55) | `img/PKG-07-run4.png` | the clean state |
| SPARQL, run 4 | `img/PKG-07-run4-sparql.png` | error 0 (valid 31 105, unverifiable 111 046, warning 11 700, invalid 205) |
| SPARQL, Error filter, run 4 | `img/PKG-07-run4-sparql-error.png` | no row |

Run 3 → run 4 (after adding the `epo-con` namespace): only SPARQL changes — the 2 184 errors become
105 valid, 2 062 unverifiable and 17 warning results; the XPath report (1028 / 988) and the SHACL
report (43 rows, 1 084 violations) are identical.

## The ND-LotAwardCriteria rule (FIND-134)

Rule `6b140b93eb687b428af7db0d` has the condition `if( exists(cbc:CalculationExpression) or
exists(cbc:Description))`, which does not parse (XPST0003). In the XPath report the element
`ND-LotAwardCriteria` is **present and shown as covered** (Found ✓, Notices 85), and its condition box
is drawn with a red border, i.e. `meets_xpath_condition: false` — exactly as a valid condition that
no file satisfies. So the rule is neither missing nor flagged: it is **wrong**, silently. The parse
error appears only in the backend log; no screen distinguishes "condition false" from "condition
invalid". (Same in run 3 and run 4.)

## Observations

- The SPARQL errors of run 3 can be found (Error filter, 13 rows, the `<^>` prefix visible in the
  query), but no screen says *why* a query errored: the chips open the list of files only, and no
  message is shown at package or suite level (FIND-016 confirmed on the report screen).
- The first open of a state costs minutes: four parallel requests each parse the 73 MB state and
  ship up to 164 MB of JSON; during run 4 the first capture timed out after 2 min and the second took
  8 min. The page then stores the slices in IndexedDB.
- The SHACL report can only show violations: 1 084 violations, 0 valid/info/warning, so the
  "Compliance" donut is always 100 % red when anything fails and says nothing about what passed.
- The Details card for SPARQL is titled "Coverage (SPARQL)" (and SHACL "Coverage (SHACL)") while the
  tabs say Correctness and Compliance.
- Comments are stored per `validation_element_id` and project, not per state (the state filter is
  commented out, `routes.py:226`): a comment written on run 3 also shows on run 4, marked "Foreign
  State comment".
- "Data cached." toasts pile up in the corner and cover the Found column header.
- The breadcrumb "States" (E02) lands on PKG-04 Details, not on its States tab.
