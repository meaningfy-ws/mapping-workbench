# Breadboard: PKG (mapping packages, states and validation reports)

Places are screens (ids from [index.md](../index.md)); affordances in `[brackets]`; `→` is a
connection; `⟲` stays on the place. Dialogs are named `place/state`.

## Entry points (from outside the area)

- SHELL-01 [Mapping Packages] (sidebar and stepper) → PKG-01
- TSK-01 shows the processing task started by PKG-01 [Process]; it has no link back to the package or its state.
- No other area links to PKG-02…07; PKG-05 and PKG-06 are reachable by URL only.

## PKG-01 Mapping packages (list)

- PKG-01 [Search] ⟲ (client-side) · [Refresh] ⟲ `GET /mapping_packages`
- PKG-01 [Clear Cache] ⟲ (empties the browser's report cache used by PKG-07)
- PKG-01 [Export Sources] → PKG-01/export-sources [Export] → `POST /projects/{id}/export_source_files` → zip download
- PKG-01 [Import] → PKG-01/import-dialog (= PKG-05 dialog) [Upload] → `POST /package_importer/tasks/import` → TSK-01 (task)
- PKG-01 [Add] → PKG-02
- PKG-01 [row checkbox] → [Bulk Actions] → PKG-01/bulk-actions [Process] → `POST /package_processor/tasks/process` × n → TSK-01; [Delete Packages] → confirm [Yes] → PKG-01 (reload)
- PKG-01 [chevron] → PKG-01/row-expanded [switches] [Process] → `POST /package_processor/tasks/process` → TSK-01 (task) ; [Export Latest] → zip download
- PKG-01 […] [View Last State] → `GET /mapping_packages/{id}/latest_state` → PKG-07 (or 404 toast ⟲)
- PKG-01 […] [View] → PKG-04 · [Edit] → PKG-03 · [Delete] → PKG-01/delete-confirm [Cleanup Project Assets][Yes] → PKG-01 (reload); [No] ⟲

## PKG-02 Create

- PKG-02 [← Mapping Packages] → PKG-01 · [Cancel] → PKG-01
- PKG-02 [Title][Description][Identifier][Mapping Version][EPO Version][eForms Subtype][Start Date][End Date][eForms SDK version] [Create] → `POST /mapping_packages` → PKG-01

## PKG-03 Edit

- PKG-03 [← Mapping Packages] → PKG-01 · [Cancel] → PKG-01
- PKG-03 [Edit Details] ⟲ fields of PKG-02 · [Edit Assets] ⟲ [Test Data Suites][SHACL Test Suites][SPARQL Test Suites][Value Mapping Resources]
- PKG-03 [Update] → `PATCH /mapping_packages/{id}` ⟲

## PKG-04 Package view

- PKG-04 [← Mapping Packages] → PKG-01
- PKG-04 [Details] ⟲ · [Assets] ⟲ → [card title] → TDS-01 / SHC-01 / SPQ-01 / VMR-01; [Assets] → TDS-05 / SHC-05 / SPQ-05 / VMR-05; [Edit] → TDS-03 / SHC-03 / SPQ-03 / VMR-03
- PKG-04 [Mapping Rules] ⟲ (the CM-01 table for this package) → row [Edit] → CM-03; [field link] → CM-04
- PKG-04 [Triple Map Fragments] ⟲ [fragments][Update] → `…/generic_triple_map_fragments/update_mapping_package` ⟲
- PKG-04 [States] ⟲ [Search] · row […] [View] → PKG-07 · [Delete] → confirm → `DELETE /mapping_packages/state/{sid}` ⟲ · [Export] → zip download

## PKG-05 Import (orphan page)

- PKG-05 [App] → HOME-01 · [Mapping Packages] → PKG-01
- PKG-05 [Import] → PKG-05/dialog [Type][Cleanup Project Assets][Process Package][drop zone][Upload] → `POST /package_importer/tasks/import` → TSK-01 (task)

## PKG-06 States (crashes)

- PKG-06 → error overlay (no affordance); intended: as PKG-04 [States].

## PKG-07 State view and validation reports

- PKG-07 [← Mapping Packages] → PKG-01 · [States] → PKG-04 (Details tab)
- PKG-07 [Details] ⟲ → [See more] (XPath / SPARQL / SHACL card) → the matching tab
- PKG-07 [Coverage (XPath)] / [Correctness (SPARQL)] / [Compliance (SHACL)] ⟲ (`?tab=`) — each: summary card [Export State] → zip download; Test Set Summary [suite] → `?packageid=` ⟲ (suite report); [file] → `?datasetid=` ⟲ (file report); [copy] menu; [go to file resources] → TDS-07; [Return to summary] ⟲
- PKG-07 tables: [result / coverage filter] ⟲ · [column filter] ⟲ · [sort] ⟲ · [pagination] ⟲
- PKG-07 row [comments] → PKG-07/comments [comment][priority][Add] → `POST …/validation_comments` ⟲ ; [delete comment] → `DELETE …/validation_comments/{id}`
- PKG-07 row [notices count] / [result chip] → PKG-07/notices [suite] → suite report ⟲; [file] → file report ⟲; [Go To …] → state / suite / file report ⟲ or TDS-07
- PKG-07 (SPARQL) row [XQuery] → PKG-07/xquery ⟲ · [show matched XPaths only] ⟲
- PKG-07 (XPath) row [<>] → matched elements dialog ⟲
