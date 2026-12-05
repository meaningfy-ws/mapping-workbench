# PRJ-02 Create project

| | |
|---|---|
| Route | `/app/projects/create` |
| Reached from | PRJ-01.E03 Add; SHELL-01.E23 "Create Project" (project menu); HOME-01.E01 "creating a project" |
| Roles | any logged-in, verified user |
| Source | `mapping_workbench/frontend/src/pages/app/projects/create.js:1@6cb1672c`, form `mapping_workbench/frontend/src/sections/app/project/edit-form.js:33@6cb1672c` (shared with PRJ-03) |
| Images | `img/PRJ-02.png`, `img/PRJ-02-empty-submit.png`, `img/PRJ-02-type-menu.png`, `img/PRJ-02-eforms-import.png` |
| Capture | [`captures/PRJ-02.json`](../../captures/PRJ-02.json) |

![PRJ-02](../../img/PRJ-02.png)

## Purpose

Create a project: name it, describe the source schema it maps from and the target ontology it maps
to, and optionally create a default mapping package and import the eForms SDK fields in the same
step. The new project becomes the user's session project.

## What a project is (backend model)

A project is the container of everything else: fields, CM rules, triple maps, test data, suites and
packages all carry a link to one project, and the UI always works on the user's *session project*.
The record itself is small (`mapping_workbench/backend/project/models/entity.py:67@6cb1672c`):

| Field | Type | Meaning |
|---|---|---|
| `title` | string, **unique** (index) | the project's name; required on create (`ProjectCreateIn`, `entity.py:47`) |
| `description` | string, optional | free text |
| `version` | string, optional | the project's own version label (free text, no format) |
| `source_schema.title` / `.description` / `.version` | strings, optional | what is being mapped *from*, e.g. "eForms SDK", version "1.13" |
| `source_schema.type` | enum `JSON` \| `XSD`, optional | the kind of source: `XSD` = plain XML schema, `JSON` = eForms (the SDK describes fields in JSON, `entity.py:17`). It decides which create options are offered (E14–E17). |
| `target_ontology.title` / `.description` / `.version` / `.uri` | strings, optional | what is being mapped *to*, e.g. ePO 4.0.0 and its namespace URI |
| `created_at`, `updated_at`, `created_by`, `updated_by` | from `BaseEntity` | audit fields; the list shows `created_at` |

All these fields are descriptive: nothing in the backend reads the source or target versions or the
ontology URI to drive processing (the ontology files and fields are imported separately). Only
`source_schema.type` changes behaviour, and only in this form.

## Regions

1. **Shell** (SHELL-01).
2. **Back link** "Overview".
3. **Card "Create Project"**: Title*, Description, Version.
4. **Card "Target Ontology"** (left) and **card "Source Schema"** (right).
5. **Options card**: Create DEFAULT Package; for type "XML (eForms)" also Automatically discover
   namespaces and Import eForms XSD, which opens SDK Version(s)* and GitHub Repository URL.
6. **Buttons**: Create, Cancel.

## Active elements

| id | region | kind | label | does / validation | API call | leads to |
|---|---|---|---|---|---|---|
| PRJ-02.E01 | back | link `#back_to_projects` | Overview | navigate (to the home page, not to the list) | — | `/` (HOME-01) |
| PRJ-02.E02 | project | text input `title` | Title * | required ("Title is required"), ≤ 255 (`edit-form.js:148`); also the HTML `required` attribute, so the browser's "Please fill out this field." shows first | — | — |
| PRJ-02.E03 | project | textarea `description` | Description | ≤ 2048 | — | — |
| PRJ-02.E04 | project | text input `version` | Version | ≤ 255 | — | — |
| PRJ-02.E05 | target ontology | text input `target_ontology.title` | Title | no validation | — | — |
| PRJ-02.E06 | target ontology | textarea `target_ontology.description` | Description | no validation | — | — |
| PRJ-02.E07 | target ontology | text input `target_ontology.version` | Version | no validation | — | — |
| PRJ-02.E08 | target ontology | text input `target_ontology.uri` | URI | no validation (not checked to be a URI) | — | — |
| PRJ-02.E09 | source schema | text input `source_schema.title` | Title | no validation | — | — |
| PRJ-02.E10 | source schema | textarea `source_schema.description` | Description | no validation | — | — |
| PRJ-02.E11 | source schema | text input `source_schema.version` | Version | no validation | — | — |
| PRJ-02.E12 | source schema | select `#ssType` (`source_schema.type`) | Type | XML (`XSD`), **XML (eForms)** (`JSON`, default); JSON, CSV, SQL (MySQL/PostgreSQL) listed as "(In development)" and disabled (`edit-form.js:41`) | — | `img/PRJ-02-type-menu.png` |
| PRJ-02.E13 | options | checkbox `with_default_mapping_package` | Create DEFAULT Package | after create, creates a package "Default" for the new project | `POST /mapping_packages/create_default?project_id=…` (`edit-form.js:171`) | — |
| PRJ-02.E14 | options (eForms only) | checkbox `automatically_discover_namespaces` | Automatically discover namespaces | after create, starts a term-discovery task — for the *previous* session project (see Observations) | `POST /ontology/tasks/discover_terms` (`edit-form.js:191`) | toast |
| PRJ-02.E15 | options (eForms only) | checkbox `import_eform.checked` | Import eForms XSD | shows E16–E17; before create, the versions are checked; after create, an import task starts | `POST /fields_registry/check_import_eforms_xsd`, then `POST /fields_registry/tasks/import_eforms_xsd` (`edit-form.js:124`, `:95`) | `img/PRJ-02-eforms-import.png` |
| PRJ-02.E16 | options (import) | text input `import_eform.branch_or_tag_name` | SDK Version(s) * | required (HTML only), "separated by comma (,)"; errors from the check are shown as red alerts: duplicates, invalid versions, versions not in the repository, invalid repository URL | — | — |
| PRJ-02.E17 | options (import) | text input `import_eform.github_repository_url` | GitHub Repository URL | optional (backend default: the OP-TED eForms SDK repository) | — | — |
| PRJ-02.E18 | buttons | submit `#create_button` | Create | validates, then the sequence below | `POST /projects` | stays on the page, then reload on `/` (HOME-01) |
| PRJ-02.E19 | buttons | link `#cancel_button` | Cancel | navigate | — | PRJ-01 |

Create sequence (`edit-form.js:156`): (1) if E15 is ticked, check the versions and stop on any
error ("Creating Project with Importing eForm Fields canceled."); (2) `POST /projects`; (3) if E13,
create the Default package; (4) toast "Project Created"; (5) reload the project list; (6) if type is
eForms: start the fields import (E15) and term discovery (E14); (7) **make the new project the
session project** (`POST /users/set_project_for_current_user_session`) and reload on `/`.

Check: 46 interactive nodes = 18 page + 28 shell.

Detail (phase 3): the default capture lists 46 interactive nodes: 18 page nodes — E01–E11 (11),
E12 (2 nodes: combobox and hidden input), E13–E15 (3), E18, E19 — all matched (E16–E17 appear only
with E15 ticked); 28 shell nodes (SHELL-01).

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/PRJ-02.png` | empty form, type "XML (eForms)", the three eForms options shown |
| empty-submit | `img/PRJ-02-empty-submit.png` | Create with no title: the browser's "Please fill out this field." on Title (the Yup message is not reached) |
| type-menu | `img/PRJ-02-type-menu.png` | the Type list: XML, XML (eForms), three disabled "(In development)" types |
| eforms-import | `img/PRJ-02-eforms-import.png` | Import eForms XSD ticked: SDK Version(s)* and GitHub Repository URL; Create with an empty version is stopped by the browser |

Not captured: a successful create (it switches the session project for the shared admin user — rule
1 of the brief); the capture record "ZZ capture project" was created through `POST /projects`
instead. Version-check errors were not triggered (would call GitHub).

## Observations

- **Creating a project switches the user's session project** to the new one without asking
  (`edit-form.js:199`); for a user who only wanted to add a project this changes every other page.
- **"Automatically discover namespaces" works on the wrong project**: discovery is started before
  the session project is switched and reads the session project from the browser
  (`api/ontology-terms/index.js:37`), so it runs on the project the user was in before; and a new
  project has no ontology files to discover from anyway (finding).
- The type labels and stored values disagree: "XML (eForms)" is stored as `JSON` and "XML" as `XSD`;
  the list and view pages show the stored code (`JSON`), so the user sees a different name for the
  same choice on each screen (finding, cosmetic).
- "Overview" (E01) leads to the home page, not back to the project list.
- Duplicate titles are rejected by the database (unique index, `backend/project/services/api.py:43`);
  the form shows the backend error text in a toast.
- React warns "Each child in a list should have a unique key" for the Type options: the three
  disabled options have no `value`, so their key is `undefined` (`edit-form.js:384`).
