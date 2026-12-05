# Breadboard: SPQ (SPARQL test suites)

Places are screens (ids from [index.md](../index.md)); affordances in `[brackets]`; `→` is a
connection; `⟲` stays on the place. Dialogs are named `place/state`.

## Entry points (from outside the area)

- SHELL-01 [Quality Control] (sidebar and stepper) → SPQ-01
- HOME-01 [Generate], [SPARQL ASK assertions] → SPQ-01
- SHC-01 [SPARQL Suites] tab → SPQ-01
- Package form (PKG): the SPARQL suite selector lists every suite except `cm_assertions`; no link into SPQ.
- Package resources card (a PKG screen; `sections/app/file-manager/file-resource-collections-list.js:71`, `:83`) → SPQ-05 (resource manager) and SPQ-03 (edit) for the suites linked to the package; its card header → SPQ-01 (`file-resource-collections-card.js:44`).

## SPQ-01 SPARQL test suites (list)

- SPQ-01 [SHACL Suites] → SHC-01
- SPQ-01 [Search] ⟲ (client-side filter)
- SPQ-01 [Import SPARQL Test Suites] → SPQ-01/import [ZIP dropzone] → `POST /sparql_test_suites/tasks/import` → SPQ-01
- SPQ-01 [Add] → SPQ-02
- SPQ-01 [row checkbox] / [select all] → [To Packages] → SPQ-01/to-packages [package checkboxes][Assign] → `POST …/assign_mapping_packages` → SPQ-01
- SPQ-01 [chevron] → SPQ-01/expanded [Edit] (per query) → SPQ-07
- SPQ-01 […] → [Upload] → upload dialog → SPQ-01
- SPQ-01 […] → [Assets] → SPQ-05
- SPQ-01 […] → [Edit] → SPQ-03
- SPQ-01 […] → [Delete] → SPQ-01/delete-confirm [Yes] → SPQ-01 (reload); [No] → SPQ-01

## SPQ-02 Create suite

- SPQ-02 [← SPARQL Test Suites] → SPQ-01
- SPQ-02 [Title][Type][Description][All Packages][package] [Create] → `POST /sparql_test_suites` → SPQ-01
- SPQ-02 [Cancel] → SPQ-01

## SPQ-03 Edit suite

- SPQ-03 [← SPARQL Test Suites] → SPQ-01
- SPQ-03 [Title][Type][Description] [Update] → `PATCH /sparql_test_suites/{id}` ⟲
- SPQ-03 [Resources] → SPQ-05
- SPQ-03 [Cancel] → SPQ-01

## SPQ-04 View suite (no inbound link)

- SPQ-04 [← SPARQL Test Suites] → SPQ-01
- SPQ-04 [Edit] → SPQ-03
- SPQ-04 [Delete] → `DELETE /sparql_test_suites/{id}` (no confirm) → SPQ-01

## SPQ-05 Resource manager (queries)

- SPQ-05 [App] → HOME-01
- SPQ-05 [SPARQL Test Suites] → SPQ-01
- SPQ-05 [Upload] → SPQ-05/upload [Format][Type][dropzone] → `POST …/{id}/file_resources` → SPQ-05
- SPQ-05 [Add] → SPQ-06
- SPQ-05 [grid] / [list] ⟲
- SPQ-05 [query title] / [icon] → SPQ-07
- SPQ-05 [⋮] → [Copy Link] ⟲ (no effect) · [Edit] → SPQ-07 · [Delete] → `DELETE …/file_resources/{fid}` (no confirm) ⟲
- SPQ-05 [pagination] ⟲

## SPQ-06 Create query

- SPQ-06 [← SPARQL Test File Resources] → SPQ-05
- SPQ-06 [Title][Type][Description][Path][Filename][Format][Content][Upload File] [Create] → `POST …/{id}/file_resources` → SPQ-05
- SPQ-06 [Cancel] → SPQ-01

## SPQ-07 Edit query

- SPQ-07 [← SPARQL Test File Resources] → SPQ-05
- SPQ-07 [fields][Content] [Update] → `PATCH …/file_resources/{fid}` → SPQ-07 (reload)
- SPQ-07 [Cancel] → SPQ-01

## SPQ-08 View query (no inbound link; shows the suite)

- SPQ-08 [← SPARQL Test Suites] → SPQ-01
- SPQ-08 [Edit] → SPQ-03 (suite)
- SPQ-08 [Delete] → `DELETE /sparql_test_suites/{id}` (suite, no confirm) → SPQ-01

## Reachability

- SPQ-04 and SPQ-08 have no inbound connection from any screen (URL only).
- Every other place is reachable from SPQ-01.
- Leaving the area: HOME-01 (breadcrumb), SHC-01 (tab), shell.

## Effects outside the area

- Assign (SPQ-01/to-packages) and Create with packages (SPQ-02) change mapping packages (PKG).
- Delete of a suite unlinks it from all packages (`backend/sparql_test_suite/services/api.py:71`).
- Package processing (PKG) regenerates the `cm_assertions` queries in the package state; it does not
  read what SPQ-07 edits for that suite.
