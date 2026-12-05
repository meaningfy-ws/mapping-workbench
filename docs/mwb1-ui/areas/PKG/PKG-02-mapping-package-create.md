# PKG-02 Create mapping package

| | |
|---|---|
| Route | `/app/mapping-packages/create` |
| Reached from | PKG-01.E07 |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/mapping-packages/create.js:22@6cb1672c`, form `mapping_workbench/frontend/src/sections/app/mapping-package/edit-form.js:30@6cb1672c` (shared with PKG-03); model `mapping_workbench/backend/mapping_package/models/entity.py:53@6cb1672c` |
| Images | `img/PKG-02.png`, `img/PKG-02-errors.png`, `img/PKG-02-created.png` |
| Capture | `captures/PKG-02.json`, `-errors`, `-created` |

![PKG-02](../../img/PKG-02.png)

## Purpose

Create an empty mapping package (metadata only) in the session project. Assets (test data, SHACL and
SPARQL suites, value mapping resources) can only be attached afterwards, in PKG-03 "Edit Assets".

## Regions

1. **Back link** "Mapping Packages".
2. **Card "Create Mapping Package"**: nine fields.
3. **Action card**: Create, Cancel.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| PKG-02.E01 | header | link | ← Mapping Packages | navigate | — | PKG-01 |
| PKG-02.E02 | form | text field | Title * | Yup required ("Title is required"), max 255; also HTML `required`, so the browser bubble "Please fill out this field." shows first | — | — |
| PKG-02.E03 | form | text area | Description | Yup max 2048 | — | — |
| PKG-02.E04 | form | text field | Identifier * | Yup required ("Identifier is required"), max 255; no format or uniqueness check | — | — |
| PKG-02.E05 | form | text field | Mapping Version | free text | — | — |
| PKG-02.E06 | form | text field | EPO Version | free text | — | — |
| PKG-02.E07 | form | text field | eForms Subtype | comma-separated; split and trimmed into a list on submit | — | — |
| PKG-02.E08 | form | text field | Start Date (helper "YYYY-MM-DD") | free text, no date picker, no format check; empty → null | — | — |
| PKG-02.E09 | form | text field | End Date (helper "YYYY-MM-DD") | as E08 | — | — |
| PKG-02.E10 | form | text field | eForms SDK version | comma-separated list, as E07 | — | — |
| PKG-02.E11 | actions | submit button | Create | creates the package in the session project; toast reads "**Updating...**" then "Mapping Package created" (labels swapped, `edit-form.js:64`); then navigates to the list | POST `/mapping_packages` (API-MAPPING-PACKAGES-02) | PKG-01 — `img/PKG-02-created.png` |
| PKG-02.E12 | actions | link button | Cancel | navigate | — | PKG-01 |

Check: 40 interactive nodes = 12 page + 28 shell.

Detail (phase 3): 12 page nodes, all matched (E01–E12; E08 and E09 are two inputs on one line).

## States

| State | Image | Notes |
|---|---|---|
| default | `img/PKG-02.png` | empty form |
| validation | `img/PKG-02-errors.png` | Create on the empty form: the browser's "Please fill out this field." on Title (the page is scrolled so the bubble sits over the stepper) |
| created | `img/PKG-02-created.png` | "ZZ capture package" / `zz_capture_package`, subtypes "1, 2", SDK "1.13": `POST /mapping_packages` 201, list reloaded with the new row "Unprocessed"; deleted afterwards via PKG-01.E20 |

## Observations

- No tabs on create: the package starts with no assets and cannot be processed usefully until
  PKG-03 "Edit Assets" links them.
- Dates are free text with only a helper hint; the API stores whatever parses (or fails).
- The toast during creation says "Updating..." (and "Creating..." during an update).
