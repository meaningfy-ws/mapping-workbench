# FN-05 Import eForms SDK fields

| | |
|---|---|
| Route | `/app/fields-and-nodes/overview/import` |
| Reached from | FN-01.E10 (Import eForms XSD) |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/fields-and-nodes/overview/import.js:32@6cb1672c`; backend check `mapping_workbench/backend/fields_registry/entrypoints/api/routes.py:196@6cb1672c`, task `routes.py:233@6cb1672c`, import `mapping_workbench/backend/fields_registry/services/import_fields_registry.py:312@6cb1672c` |
| Images | `img/FN-05.png`, `img/FN-05-empty-submit.png`, `img/FN-05-validation-errors.png` |
| Capture | [`captures/FN-05.json`](../../captures/FN-05.json) |

![FN-05](../../img/FN-05.png)

## Purpose

Load one or more eForms SDK versions into the project's fields and nodes, from the application's
SDK pool or from a GitHub repository of the SDK.

## Regions

Back link; card "Import eForms XSD" (error alerts when the check fails, two fields); action card.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| FN-05.E01 | top | link | ← Fields Overview | navigate | — | FN-01 |
| FN-05.E02 | form | text input `branch_or_tag_name` | SDK Version(s) * ("separated by comma (,)") | required (browser `required` and Yup "Branch or Tag name is required"); versions such as `1.13.3, 1.14.0` | — | — |
| FN-05.E03 | form | text input `github_repository_url` | GitHub Repository URL | optional, ≤ 1024 characters; needed only for versions not in the pool | — | — |
| FN-05.E04 | actions | submit button | Import | 1) checks the versions; on any problem shows the alerts and the toast "Importing eForm Fields canceled."; 2) otherwise starts the import task; toast "`<task name>` successfully started." | 1) `POST /fields_registry/check_import_eforms_xsd`; 2) `POST /fields_registry/tasks/import_eforms_xsd` (not run) | stays; task in TSK |

Check: 32 interactive nodes = 4 page + 28 shell.

Detail (phase 3): 32 interactive nodes: 4 page nodes (E01–E04) and 28 shell nodes (SHELL-01).

## How the import works (from the code)

- **Check** (`routes.py:202`), read only: splits the versions; reports duplicates, invalid formats
  (`find_invalid_eforms_sdk_version_formats`), which versions are already in the **pool**
  (`pool_sdk_fields`, an application-wide cache of SDK versions shared by all projects; locally only
  1.13.3, 1563 fields); for versions not in the pool, checks that the URL is a GitHub URL and that the
  versions exist there. The page shows: "[…]: Duplicate(s)", "[…]: Invalid version(s)", "[…]
  version(s) not found in the remote repository.", "Invalid GitHub repository URL"
  (`import.js:60`).
- **Task** "Importing eForms SDK versions: …" (`routes.py:239`): for each version, copies the pool's
  fields into the project (`import_eforms_fields_from_pool_to_project`,
  `import_fields_registry.py:78`): an element already in the project (same hash id) gets the version
  added to its `versions`; a new one is created. A version missing from the pool is downloaded from
  the GitHub repository into the pool first; without a URL it is skipped with a warning and the step
  is FAILED.
- A confirmation dialog listing pool / remote versions exists
  (`sections/app/fields-registry/eforms-import-validation.js`) but is commented out (`import.js:196`).

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/FN-05.png` | empty form |
| empty-submit | `img/FN-05-empty-submit.png` | browser tooltip "Please fill out this field." on SDK Version(s) (the native `required` fires before Yup) |
| validation-errors | `img/FN-05-validation-errors.png` | input `abc, abc`, no URL: "[abc]: Duplicate(s)", "[abc, abc]: Invalid version(s)", "Invalid GitHub repository URL", error toast; only the check call was made, no task started |

The import itself was not run (brief rule 3).

## Observations

- The URL field has no default and no hint: importing any version not already in the pool needs the
  user to know the SDK repository URL (e.g. `https://github.com/OP-TED/eForms-SDK`), and a blank URL is
  reported as "Invalid GitHub repository URL" rather than "URL needed for versions not in the pool"
  (finding).
- "Invalid version(s)" repeats duplicates (`[abc, abc]`).
- The page has no tabs and no list of the versions already imported into the project.
- The button label and menu say "Import eForms XSD", but what is imported is the SDK's `fields.json`
  and notice-type structures, not XSD files.
