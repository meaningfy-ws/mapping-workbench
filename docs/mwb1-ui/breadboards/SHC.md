# Breadboard: SHC (SHACL test suites)

Places are screens (ids from [index.md](../index.md)); affordances in `[brackets]`; `→` is a
connection; `⟲` stays on the place. Same shape as [SPQ](SPQ.md); differences are noted.

## Entry points (from outside the area)

- SPQ-01 [SHACL Suites] tab → SHC-01
- HOME-01 [Add SHACL shapes] → SHC-01
- Not from SHELL-01: the shell's "Quality Control" opens SPQ-01.
- Package resources card (a PKG screen; `sections/app/file-manager/file-resource-collections-list.js:71`, `:83`) → SHC-05 / SHC-03 for linked suites; card header → SHC-01.

## SHC-01 SHACL test suites (list)

- SHC-01 [SPARQL Suites] → SPQ-01
- SHC-01 [Search] ⟲
- SHC-01 [Import SHACL Test Suites] → SHC-01/import [ZIP dropzone] → `POST /shacl_test_suites/tasks/import` → SHC-01
- SHC-01 [Add] → SHC-02
- SHC-01 [row checkbox] / [select all] → [To Packages] → assign dialog [Assign] → `POST …/assign_mapping_packages` → SHC-01
- SHC-01 [chevron] → expanded row [Edit] (per shape file) → SHC-07
- SHC-01 […] → [Upload] → upload dialog → SHC-01 · [Assets] → SHC-05 · [Edit] → SHC-03 · [Delete] → SHC-01/delete-confirm [Yes] → SHC-01 (reload)

## SHC-02 Create suite

- SHC-02 [← SHACL Test Suites] → SHC-01
- SHC-02 [Title][Description][All Packages][package] [Create] → `POST /shacl_test_suites` → SHC-01 (no Type field)
- SHC-02 [Cancel] → SHC-01

## SHC-03 Edit suite

- SHC-03 [← SHACL Test Suites] → SHC-01
- SHC-03 [Title][Description] [Update] → `PATCH /shacl_test_suites/{id}` ⟲
- SHC-03 [Resources] → SHC-05
- SHC-03 [Cancel] → SHC-01

## SHC-04 View suite (no inbound link)

- SHC-04 [← SHACL Test Suites] → SHC-01
- SHC-04 [Edit] → SHC-03
- SHC-04 [Delete] → `DELETE /shacl_test_suites/{id}` (no confirm) → SHC-01

## SHC-05 Resource manager (shape files)

- SHC-05 [App] → HOME-01 · [SHACL Test Suites] → SHC-01
- SHC-05 [Upload] → SHC-05/upload [Format SHACL.TTL][dropzone] → `POST …/{id}/file_resources` → SHC-05
- SHC-05 [Add] → SHC-06
- SHC-05 [grid] / [list] ⟲
- SHC-05 [file title] / [icon] → SHC-07
- SHC-05 [⋮] → [Copy Link] ⟲ (no effect) · [Edit] → SHC-07 · [Delete] → `DELETE …/file_resources/{fid}` (no confirm) ⟲

## SHC-06 Create shape file

- SHC-06 [← SHACL Test File Resources] → SHC-05
- SHC-06 [Title][Description][Path][Filename][Format][Content][Upload File] [Create] → `POST …/{id}/file_resources` → SHC-05
- SHC-06 [Cancel] → SHC-01

## SHC-07 Edit shape file

- SHC-07 [← SHACL Test File Resources] → SHC-05
- SHC-07 [fields][Content] [Update] → `PATCH …/file_resources/{fid}` → SHC-07 (reload)
- SHC-07 [Cancel] → SHC-01

## SHC-08 View shape file (no inbound link; shows the suite)

- SHC-08 [← SHACL Test Suites] → SHC-01 · [Edit] → SHC-03 · [Delete] → suite deleted → SHC-01

## Reachability

- SHC-04 and SHC-08 have no inbound connection (URL only). SHC-01 itself is reachable only through
  the SPQ-01 tab and HOME-01.
