# PKG-03 Edit mapping package

| | |
|---|---|
| Route | `/app/mapping-packages/[id]/edit` (`id` = package) |
| Reached from | PKG-01.E17 |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/mapping-packages/[id]/edit.js:21@6cb1672c`, form `mapping_workbench/frontend/src/sections/app/mapping-package/edit-form.js:30@6cb1672c`, asset selectors `mapping_workbench/frontend/src/components/app/list-selector/select.js:11@6cb1672c` |
| Images | `img/PKG-03.png` (ZZ capture package), `img/PKG-03-assets.png`, `img/PKG-03-updated.png`, `img/PKG-03-imported.png` (the imported eForms package) |
| Capture | `captures/PKG-03.json`, `-assets`, `-updated`, `-imported` |

![PKG-03](../../img/PKG-03.png)

## Purpose

Change a package's metadata and choose which of the project's test data suites, SHACL suites,
SPARQL suites and value mapping resources belong to it (its "assets"), i.e. what package processing
will transform and validate.

## Regions

1. **Back link** "Mapping Packages"; **header**: package title (h4), id chip.
2. **Tabs**: Edit Details, Edit Assets (local state, not in the URL).
3. **Edit Details card**: the fields of PKG-02.
4. **Edit Assets**: four cards, one multi-select each.
5. **Action card**: Update, Cancel (shared by both tabs).

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| PKG-03.E01 | header | link | ← Mapping Packages | navigate | — | PKG-01 |
| PKG-03.E02 | tabs | tab | Edit Details | shows E04–E12 | — | `img/PKG-03.png` |
| PKG-03.E03 | tabs | tab | Edit Assets | shows E13–E16 | GET `/test_data_suites`, `/shacl_test_suites`, `/sparql_test_suites`, `/resource_collections` (`?project=…&page=0`) | `img/PKG-03-assets.png` |
| PKG-03.E04 | details | text field | Title * | as PKG-02.E02 | — | — |
| PKG-03.E05 | details | text area | Description | as PKG-02.E03 | — | — |
| PKG-03.E06 | details | text field | Identifier * | as PKG-02.E04; editable, though states and exports are named by it | — | — |
| PKG-03.E07 | details | text field | Mapping Version | as PKG-02.E05 | — | — |
| PKG-03.E08 | details | text field | EPO Version | as PKG-02.E06 | — | — |
| PKG-03.E09 | details | text field | eForms Subtype | the stored list shown joined by "," (`1,2`); split again on submit only if changed | — | — |
| PKG-03.E10 | details | text field | Start Date | as PKG-02.E08 | — | — |
| PKG-03.E11 | details | text field | End Date | as PKG-02.E09 | — | — |
| PKG-03.E12 | details | text field | eForms SDK version | as E09 | — | — |
| PKG-03.E13 | assets | multi-select (chips) | Test Data Suites | the project's test data suites; chosen ids go into the form value | — | — |
| PKG-03.E14 | assets | multi-select | SHACL Test Suites | as E13 | — | — |
| PKG-03.E15 | assets | multi-select | SPARQL Test Suites | as E13 | — | — |
| PKG-03.E16 | assets | multi-select | Value Mapping Resources | resource collections, as E13 | — | — |
| PKG-03.E17 | actions | submit button | Update | saves metadata **and** the four asset lists in one call; toast "Creating..." then "Mapping Package updated"; the page stays | PATCH `/mapping_packages/{id}` (API-MAPPING-PACKAGES-04) | PKG-03 — `img/PKG-03-updated.png` |
| PKG-03.E18 | actions | link button | Cancel | navigate | — | PKG-01 |

Check: 42 interactive nodes = 14 page + 28 shell.

Detail (phase 3): 14 page nodes, all matched (E01; E02–E03 as one tab strip; E04–E12; E17; E18).
The four selects of the Assets tab are counted in `captures/PKG-03-assets.json`.

## States

| State | Image | Notes |
|---|---|---|
| default | `img/PKG-03.png` | ZZ capture package |
| Edit Assets | `img/PKG-03-assets.png` | four empty selectors for the ZZ package |
| updated | `img/PKG-03-updated.png` | Mapping Version "0.0.1" + Update: PATCH 200, form stays |
| imported package | `img/PKG-03-imported.png` | the eForms package, read only (not submitted) |

## Observations

- Update always re-sends the four asset lists, also from the Details tab; on the imported package
  an Update would rewrite `sparql_test_suites` and so silently replace the wrong DBRef collection of
  FIND-087 (not done: imported data).
- The asset selectors write into the form's arrays in place (`select.js:56`) instead of through
  Formik; leaving the page with unsaved changes gives no warning.
- The package's CM rules and triple map fragments are not edited here: rules are linked on CM
  screens, fragments on PKG-04 "Triple Map Fragments".
