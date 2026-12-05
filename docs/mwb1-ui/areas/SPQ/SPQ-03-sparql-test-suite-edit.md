# SPQ-03 Edit SPARQL test suite

| | |
|---|---|
| Route | `/app/sparql-test-suites/[id]/edit` (`id` = suite id) |
| Reached from | SPQ-01.E15; SPQ-04.E03 |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/sparql-test-suites/[id]/edit.js:22@6cb1672c`; form `mapping_workbench/frontend/src/sections/app/file-manager/file-collection-edit-form.js:28@6cb1672c` |
| Images | `img/SPQ-03.png` (`cm_assertions`), `img/SPQ-03-zz.png` (ZZ suite), `img/SPQ-03-updated.png` |
| Capture | [`captures/SPQ-03.json`](../../captures/SPQ-03.json), `-zz`, `-updated` |

![SPQ-03](../../img/SPQ-03.png)

## Purpose

Change a suite's title, type and description, or jump to its queries.

## Regions

1. **Back link** "SPARQL Test Suites", **header**: suite title (h4) and id chip.
2. **Card "Edit SPARQL Test Suite"**: Title, Type, Description. (No package list: package links are
   edited only on create, in SPQ-01 "To Packages" or in the package form.)
3. **Action card**: Update, Resources, Cancel.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| SPQ-03.E01 | Header | link | ← SPARQL Test Suites | navigate | — | SPQ-01 |
| SPQ-03.E02 | Form | text field | Title * | as SPQ-02.E02 (required, max 255) | — | — |
| SPQ-03.E03 | Form | select | Type | as SPQ-02.E03 | — | — |
| SPQ-03.E04 | Form | text area | Description | max 2048 | — | — |
| SPQ-03.E05 | Actions | submit button | Update | saves; toast "SPARQL Test Suite updated"; stays on the page with the new values | `PATCH /sparql_test_suites/{id}` | SPQ-03 |
| SPQ-03.E06 | Actions | button | Resources | navigate | — | SPQ-05 |
| SPQ-03.E07 | Actions | link button | Cancel | navigate | — | SPQ-01 |

Check: 36 interactive nodes = 8 page + 28 shell.

Detail (phase 3): 36 interactive nodes: 8 page nodes (E01–E07 plus the select's hidden input), all
matched; 28 shell nodes (SHELL-01).

## States

| State | Image | Notes |
|---|---|---|
| default | `img/SPQ-03.png` | `cm_assertions`, Type "CM Assertions", no description — editable and savable like any suite |
| zz | `img/SPQ-03-zz.png` | the `ZZ capture SPARQL suite`, type Integration Tests |
| updated | `img/SPQ-03-updated.png` | after Update of the ZZ description: `PATCH` 200, toast |
| loading | — | while the suite loads the page body is empty (the page returns nothing until data arrive) |

## Observations

- Renaming `cm_assertions` here would make package processing stop finding it: the regenerated suite
  is matched by title (`backend/package_validator/services/sparql_cm_assertions.py:289`). The UI does
  not warn.
- Console: "React has detected a change in the order of Hooks" and "Expected static flag was
  missing" on every load: the page returns early (`if (!router.isReady) return;`, `edit.js:24`)
  before calling the `useItem` hook (`edit.js:32`). Same pattern in SPQ-04, SPQ-06, SPQ-07, SPQ-08 and
  all SHC pages with an `[id]`.
