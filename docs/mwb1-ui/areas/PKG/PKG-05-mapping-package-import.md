# PKG-05 Import mapping packages

| | |
|---|---|
| Route | `/app/mapping-packages/import` |
| Reached from | url only: no link points here (the same dialog opens from PKG-01.E06) |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/mapping-packages/import.js:18@6cb1672c`, dialog `mapping_workbench/frontend/src/sections/app/mapping-package/package-importer.js:25@6cb1672c`; backend `mapping_workbench/backend/package_importer/entrypoints/api/routes.py:60@6cb1672c`, `mapping_workbench/backend/package_importer/services/import_mapping_suite.py:84@6cb1672c` |
| Images | `img/PKG-05.png`, `img/PKG-05-dialog.png` |
| Capture | `captures/PKG-05.json`, `-dialog` |

![PKG-05](../../img/PKG-05.png)

## Purpose

Import one or more mapping packages from zip archives (a package folder with its conceptual
mappings, transformation files, test data, SHACL shapes and SPARQL queries) into the session project.

## Regions

1. **Header** "Mapping Packages", breadcrumbs App › Mapping Packages › Import.
2. **Import button**.
3. **Dialog "Import Packages"**: Type, After Import options, file drop zone.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| PKG-05.E01 | breadcrumbs | link | App | navigate | — | HOME-01 |
| PKG-05.E02 | breadcrumbs | link | Mapping Packages | navigate | — | PKG-01 |
| PKG-05.E03 | page | button `#import_button` | Import | opens the dialog | — | `img/PKG-05-dialog.png` |
| PKG-05.E04 | dialog | icon button | (×) | closes; the chosen files are cleared on every open/close | — | — |
| PKG-05.E05 | dialog | select | Type * (eForms, Standard; default eForms) | sent as `package_type`; decides which importer reads the archive | — | — |
| PKG-05.E06 | dialog | checkbox | Cleanup Project Assets | after import, remove the project's shareable resources no package uses (`import_mapping_suite.py:106`) | — | — |
| PKG-05.E07 | dialog | checkbox | Process Package | after import, start package processing on the new package | — | — |
| PKG-05.E08 | dialog | file drop zone | Click to upload or drag and drop — "Required name: {PACKAGE_NAME}.zip" | accepts `.zip` only (`application/zip`); several files can be queued, each with a remove button, plus Remove All | — | — |
| PKG-05.E09 | dialog | button | Upload (shown once files are queued) | for **one** file: runs the import as a server task (`run_as_task=true`), toast "… successfully started"; for **several** files: imports each synchronously, then, if E07 is ticked, starts processing for each imported package; closes the dialog | POST `/package_importer/tasks/import` multipart `{file, package_type, trigger_package_processing, cleanup_project, project, run_as_task}` (API-PACKAGE-IMPORTER-03); with E07 and several files also POST `/package_processor/tasks/process` (API-PACKAGE-PROCESSOR-01) | toast; task in TSK-01 |

Validation (from the code): only the drop zone's file type and the server's archive check ("Archive
must contain only the package folder!", `import_mapping_suite.py:100`); no name check against the
"{PACKAGE_NAME}.zip" caption, no size limit in the UI, no confirmation for Cleanup Project Assets.

Check: 31 interactive nodes = 3 page + 28 shell.

Detail (phase 3): 3 page nodes, all matched (E01–E03). The dialog adds 6 nodes (E04–E08; the two
checkboxes) in `captures/PKG-05-dialog.json`.

## States

| State | Image | Notes |
|---|---|---|
| default | `img/PKG-05.png` | header and one Import button |
| dialog | `img/PKG-05-dialog.png` | Type eForms, both options off, empty drop zone |

Not done: no archive was uploaded. An import writes into the admin's project (it merges suites,
rules, fragments, ontology files by name) and cannot be fully undone by deleting a "ZZ capture"
package, so no ZZ import was made; the upload path is described from the code.

## Observations

- An orphan page: nothing links to it; PKG-01's Import button opens the same dialog in place.
- With one file the "Process Package" choice is sent to the server task; with several files the UI
  chains processing itself, one request per package, so the two paths behave differently.
