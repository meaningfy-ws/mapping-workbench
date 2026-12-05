# Breadboard: TDS (test data suites)

Places are screens; affordances in `[brackets]`; `→` is a connection; `↺` stays on the place.
Dialogs are places inside a screen (`TDS-01/import`).

## Entry points

- SHELL-01 [Source & Target] (sidebar, stepper) → TDS-01
- ONT pages [Source Files] tab → TDS-01
- HOME-01 [Add] (step 2) → `/app/ontology-files` (FIND-001: should be TDS-01)
- PKG state file list / package report notice links / XPath validation report [file] → TDS-07
- (none) → TDS-04 only from TDS-01; TDS-08, TDS-09: URL only

## TDS-01 Test data suites

- [Source Files] ↺ · [Ontology Files] → `/app/ontology-files` · [Ontology Terms] → `/app/ontology-terms` · [Namespaces] → `/app/ontology-namespaces`
- [Search] ↺ (client filter) · [Title] [Created] sort ↺ · [rows per page] [pager] ↺
- [Import Test Data Suites] → TDS-01/import: [dropzone .zip] [Upload] → task import (`POST …/tasks/import`) → TDS-01/import closes (list not refreshed) · [×] → TDS-01
- [Create Test Data Suite] → TDS-02
- [select row] + [To Packages] → TDS-01/to-packages: [packages] [Assign] → TDS-01 (reloaded)
- [chevron] → TDS-01/expanded: file [Edit] → TDS-07 · file [Delete] → TDS-01/confirm → [Yes] ↺ file deleted
- [… ] → TDS-01/row-menu:
  - [Import test data] → TDS-01/row-upload: [Format] [dropzone] [Upload] ↺ files added · [×]
  - [View] → TDS-04
  - [Edit] → TDS-03
  - [Delete] → TDS-01/confirm → [Yes] ↺ suite deleted · [No] ↺

## TDS-02 Create suite

- [← Test Data Suites] → TDS-01 · [Cancel] → TDS-01
- [Title] [Description] [All Packages] [package…] [Create] → TDS-01 (`?id=` new)

## TDS-03 Edit suite

- [← Test Data Suites] → TDS-01 · [Cancel] → TDS-01
- [Title] [Description] [Update] ↺
- [Resources] → TDS-05 (only path from the suite pages to the file manager)

## TDS-04 View suite

- [← Test Data Suites] → TDS-01 · [Details] ↺
- [Edit] → TDS-03 · [Delete] → TDS-01 (no confirmation)

## TDS-05 Assets manager

- [App] → HOME-01 · [Test Data Suites] → TDS-01
- [Upload] → TDS-05/upload: [Format] [dropzone] [Upload] ↺ · [×] ↺
- [Add] → TDS-06
- [Search] ↺ (within the first 25 files) · [grid] [list] ↺ · [pager] ↺ (client only — files 26+ unreachable)
- [file title / icon] → TDS-07
- [⋮] → TDS-05/item-menu: [Copy Link] ↺ (no-op) · [Edit] → TDS-07 · [Delete] ↺ file deleted (no confirmation)

## TDS-06 Create file

- [← Test Data File Resources] → TDS-05 · [Cancel] → TDS-01
- [Title] [Description] [Path] [Filename] [Format] [Content] [Upload File] [Identifier] [Create] → TDS-05 (`?fid=` new)

## TDS-07 Edit file

- [← Test Data File Resources] → TDS-05 · [Cancel] → TDS-01
- [Title] [Description] [Path] [Filename] [Format] [Content] [Upload File] [Identifier]
- [Show Compare] [Process Date] ↺ (only with transform history)
- [Transform Test Data] → enables [Mapping Package]
- [RDF Manifestation] ↺ (editing it empties the form — FIND)
- [Update] ↺ (reload; with transform on, server re-transforms)

## TDS-08 View file (shows the suite)

- [← Test Data Suites] → TDS-01 · [Details] ↺
- [Edit] → TDS-03 (the suite) · [Delete] → TDS-01 (deletes the suite, no confirmation)

## TDS-09 Transform test data

- [App] → HOME-01 · [Test Data Suites] → TDS-01
- [Run] ↺ → background task "Transform all test data task" (visible in TSK Process Monitor)

## Reachability

Every TDS place is reachable from TDS-01 except TDS-08 and TDS-09 (no inbound affordance; URL only).
TDS-05 is reachable only through TDS-03 [Resources] and the back links of TDS-06/07.
