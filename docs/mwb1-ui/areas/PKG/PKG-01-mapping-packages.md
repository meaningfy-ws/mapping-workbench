# PKG-01 Mapping packages: list

| | |
|---|---|
| Route | `/app/mapping-packages` |
| Reached from | SHELL stepper "Mapping Packages" and side menu (SHELL-01); back links PKG-02.E01, PKG-03.E01, PKG-04.E01, PKG-05.E02, PKG-07.E01; redirect after create (PKG-02.E11) and after delete (E20) |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/mapping-packages/index.js:61@6cb1672c`, table `mapping_workbench/frontend/src/sections/app/mapping-package/list-table.js:213@6cb1672c` (row `:40`), process form `mapping_workbench/frontend/src/sections/app/mapping-package/components/mapping-package-process-form.js:20@6cb1672c`, bulk actions `mapping_workbench/frontend/src/sections/app/mapping-package/components/mapping-packages-bulk-actions.js:21@6cb1672c`, importer dialog `mapping_workbench/frontend/src/sections/app/mapping-package/package-importer.js:25@6cb1672c` |
| Images | `img/PKG-01.png` (run 4 in progress) and the states below |
| Capture | `captures/PKG-01.json` |

![PKG-01](../../img/PKG-01.png)

## Purpose

The project's mapping packages: one row per package with its processing status. From here the user
starts **package processing** (the run that transforms the test data and validates it, producing a
package *state* with the XPath, SPARQL and SHACL reports), opens the last state's reports, exports a
package, imports or creates packages, and deletes them.

## Regions

1. **Toolbar**: search, Refresh, Clear Cache, Export Sources, Import, Add.
2. **Table card**: "Bulk Actions" bar, the package table (Title, Identifier, Created, Status, row menu), pagination.
3. **Expanded row**: description, then the **processing form** (Process button, task switches, Export Latest).
4. **Dialogs**: row delete confirmation, Bulk Actions, Export Source Files, Import Packages (= PKG-05 dialog).

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| PKG-01.E01 | toolbar | text input | Search | client-side search on title, identifier and process status; applied on Enter or E02 | — (list already loaded) | `img/PKG-01-search.png` |
| PKG-01.E02 | toolbar | icon button (submit) | (search) | applies the typed search | — | — |
| PKG-01.E03 | toolbar | button `#refresh_button` | Refresh | reloads the list (and so the status pills) | GET `/mapping_packages?project=…&page=0` (API-MAPPING-PACKAGES-01) | — |
| PKG-01.E04 | toolbar | button `#clear_cache_button` | Clear Cache (title "Clear Validation Reports cache") | empties the browser's IndexedDB store `mapping-workbench-cache/validation_reports`, where PKG-07 keeps every report it loaded; toasts "Clearing … / … cleared" | — (browser only) | — |
| PKG-01.E05 | toolbar | button `#src_export_button` | Export Sources | opens the "Export Source Files" dialog (E33–E34) | — | `img/PKG-01-export-sources.png` |
| PKG-01.E06 | toolbar | button `#import_package_button` | Import | opens the "Import Packages" dialog: the same component and fields as PKG-05.E04–E09 | — | `img/PKG-01-import-dialog.png` |
| PKG-01.E07 | toolbar | link button `#add_package_button` | Add | navigate | — | PKG-02 |
| PKG-01.E08 | table card | button `#assign-mapping-packages_button` | Bulk Actions | disabled until a row is ticked; opens the Bulk Actions dialog (E35–E37) | — | `img/PKG-01-bulk-actions.png` |
| PKG-01.E09 | table header | checkbox | (select all) | ticks all rows of the page; indeterminate when some are ticked | — | — |
| PKG-01.E10 | table header | sort header | Title / Identifier / Created / Status | client-side sort; default Created descending | — | — |
| PKG-01.E11 | row | checkbox | — | selects the row for E08 | — | — |
| PKG-01.E12 | row | icon button (chevron) | — | expands the row: Description and the processing form E21–E30 | — | `img/PKG-01-row-expanded.png` |
| PKG-01.E13 | row, Status | pill | Processing / Processed (success) / Processed (error) / Unprocessed | not interactive; computed by the API from the **in-memory task list** of the running backend (`mapping_package/services/api.py:83`), not stored | — | — |
| PKG-01.E14 | row | icon button (…) "Actions" | — | opens the row menu | — | `img/PKG-01-row-menu.png` |
| PKG-01.E15 | row menu | menu item `#view_last_state_button` | View Last State | asks for the newest state and opens its reports; with no state the API answers 404 and the toast reads "Request failed with status code 404" | GET `/mapping_packages/{id}/latest_state` (API-MAPPING-PACKAGES-10) | PKG-07 — `img/PKG-01-no-last-state.png` |
| PKG-01.E16 | row menu | menu item | View | navigate | — | PKG-04 |
| PKG-01.E17 | row menu | menu item | Edit | navigate | — | PKG-03 |
| PKG-01.E18 | row menu | menu item `#delete_button` | Delete | opens "Delete It?" (E19–E20) | — | `img/PKG-01-delete-confirm.png` |
| PKG-01.E19 | delete confirm | checkbox | Cleanup Project Assets | also starts a task that removes the project's shareable resources no package uses any more | — | — |
| PKG-01.E20 | delete confirm | buttons | No / Yes | Yes deletes the package, its states (gate records and GridFS contents) and its specific triple map fragments, then **reloads the page** (`list-table.js:255`) | DELETE `/mapping_packages/{id}` body `{cleanup_project}` (API-MAPPING-PACKAGES-06) | PKG-01 — `img/PKG-01-deleted.png` |
| PKG-01.E21 | expanded row | submit button `#process_button` | Process | starts package processing for this package with the switched-on steps (**not pressed**: background task); label "Processing …" while the request is sent | POST `/package_processor/tasks/process` multipart `{package_id, project_id, use_only_package_state, include_package_assertions, tasks_to_run}` (API-PACKAGE-PROCESSOR-01) | toast "… successfully started"; progress in TSK-01 |
| PKG-01.E22 | expanded row | switch | Use only the Package State | on: all task switches below are disabled and processing only re-saves a state (no transform, no validation) | — | — |
| PKG-01.E23 | expanded row | switch | Transform Test Data | default on when the package has test data **and** RML mappings, else disabled with tooltip "No RML mappings OR test data found" | — | — |
| PKG-01.E24 | expanded row | switch | Validate the Mapping Package | default on; off disables E25–E29 | — | — |
| PKG-01.E25 | expanded row | switch | SHACL | needs E23 and E24 | — | — |
| PKG-01.E26 | expanded row | switch | XPATH | default on; needs E24 | — | — |
| PKG-01.E27 | expanded row | switch | SPARQL | needs E23, E24 and E26 | — | — |
| PKG-01.E28 | expanded row | switch | Generate CM Assertions Queries | needs E27 and CM rules in the package (tooltip "No CM rules found") | — | — |
| PKG-01.E29 | expanded row | switch | Include Package Assertions Queries | needs E27 and SPARQL suites in the package (tooltip "No SPARQL validations found") | — | — |
| PKG-01.E30 | expanded row | button `#export_latest_button` | Export Latest | downloads `<identifier>.zip` built from the **latest state** ("Exporting Latest …") | GET `/package_exporter/export_latest_package_state?package_id&project_id` (API-PACKAGE-EXPORTER-01) | file download |
| PKG-01.E31 | pagination | select + buttons | rows per page, first/previous/page/next/last | client-side paging | — | — |
| PKG-01.E32 | table | scroll region | — | horizontal scroll of the table (min width 1200) | — | — |
| PKG-01.E33 | Export Sources dialog | icon button | (×) | closes | — | — |
| PKG-01.E34 | Export Sources dialog | button `#upload_button` | Export | downloads `src_<project id>.zip` with the project's source files | POST `/projects/{id}/export_source_files` (API-PROJECTS-07) | file download |
| PKG-01.E35 | Bulk Actions dialog | form | (E21–E29 again) | the same processing form for all ticked packages; a switch is enabled only if **every** ticked package qualifies; Process sends one request per package (not pressed) | POST `/package_processor/tasks/process` × n | — |
| PKG-01.E36 | Bulk Actions dialog | button | Delete Packages | opens "You are about to delete n packages, proceed?" with Cleanup Project Assets | — | — |
| PKG-01.E37 | bulk delete confirm | buttons | No / Yes | deletes each ticked package, then reloads | DELETE `/mapping_packages/{id}` × n | PKG-01 |

Non-interactive columns: Title, Identifier, Created (in the user's time zone).

API calls on load: `GET /mapping_packages?project=…&page=0` (all packages; each item carries
`process_status` and `resources_metadata` {has_assertions, has_cm_rules, has_test_data,
has_mappings}, computed per request), plus the shell calls; all 200.

Check: 51 interactive nodes = 23 page + 28 shell.

Detail (phase 3): 23 page nodes, all matched: E01, E02, E03–E07, E08, E09, E10 (4 headers), E11,
E12, E14 (the icon buttons share one group with E02), E31 (6 pager nodes), E32. The expanded row and
the dialogs are counted in their state captures.

## States

| State | Image | Notes |
|---|---|---|
| default, run in progress | `img/PKG-01.png` | run 4 (17:17) running: the eForms package shows **PROCESSING** |
| Process Monitor during the run | `img/PKG-01-run4-tasks.png` | TSK-01 at the same time: "Processing Package package_eforms_sdk1.13_epo4.0" running (captured here as the PKG-side view of the run) |
| processed | `img/PKG-01-processed.png` | after run 4 finished: status pill PROCESSED (SUCCESS) |
| row expanded | `img/PKG-01-row-expanded.png` | on the ZZ capture package (no test data, no mappings): Transform, SHACL, SPARQL and the two sub-switches disabled, Validate + XPATH on; the Process and Export Latest buttons stretch to the full height of the form (cosmetic) |
| row menu | `img/PKG-01-row-menu.png` | View Last State, View, Edit, Delete |
| no last state | `img/PKG-01-no-last-state.png` | View Last State on a package that has never been processed: raw "Request failed with status code 404" toast |
| delete confirmation | `img/PKG-01-delete-confirm.png` | "Delete It?" with Cleanup Project Assets |
| after delete | `img/PKG-01-deleted.png` | ZZ capture package gone; full page reload |
| Bulk Actions dialog | `img/PKG-01-bulk-actions.png` | ZZ ticked; processing form + Delete Packages |
| Export Source Files dialog | `img/PKG-01-export-sources.png` | a single Export button |
| Import dialog | `img/PKG-01-import-dialog.png` | as PKG-05 |
| search | `img/PKG-01-search.png` | "zz" + Enter |
| empty project | `img/PKG-01-empty.png` | project "ZZ capture empty project", user zz-capture: toolbar and empty table, no message (FIND-142) |
| no session project | `img/PKG-01-no-project.png` | `GET /mapping_packages?page=0` → 424 and redirect to `/424` (FIND-140) |
| running | `img/PKG-01-running.png` | run 5 (started by the owner, 2026-12-05 19:13) in progress: status chip PROCESSING in orange |

## Observations

- The status pill comes from the task manager's memory: after a backend restart every package shows
  "Unprocessed" again, even with states saved; the run's outcome is not stored on the package.
- Processing is started from a switch form hidden in an expanded row, with no confirmation; the
  form's defaults depend on `resources_metadata`, so the same click runs different steps per package.
- The Export Sources button has an upload icon and the Import button a download icon (swapped).
- "View Last State" is the only route from this list to the reports, and it fails with a raw 404
  toast when there is no state.

Check of shell nodes: SHELL-01.
