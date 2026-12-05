# PRJ-03 Edit project

| | |
|---|---|
| Route | `/app/projects/[id]/edit` |
| Reached from | SHELL-01.E27 "Project Setup" (account menu, opens the session project); PRJ-01.E10 Edit; PRJ-04.E03 Edit |
| Roles | any logged-in, verified user |
| Source | `mapping_workbench/frontend/src/pages/app/projects/[id]/edit.js:20@6cb1672c`, form `mapping_workbench/frontend/src/sections/app/project/edit-form.js:33@6cb1672c` |
| Images | `img/PRJ-03.png`, `img/PRJ-03-delete-confirm.png`, `img/PRJ-03-updated.png` |
| Capture | [`captures/PRJ-03.json`](../../captures/PRJ-03.json) |

![PRJ-03](../../img/PRJ-03.png)

## Purpose

Change a project's title, description, version, source schema and target ontology, or delete the
project. This is the "Project Setup" page of the session project.

## Regions

1. **Shell** (SHELL-01).
2. **Back link** "Projects", project title (h4) and its id as a chip.
3. **Card "Edit Project"**: Title*, Description, Version.
4. **Card "Target Ontology"** and **card "Source Schema"** — as PRJ-02 (fields explained there).
5. **Buttons**: Update, Delete, Cancel. The create-only options card of PRJ-02 is not shown.

## Active elements

| id | region | kind | label | does / validation | API call | leads to |
|---|---|---|---|---|---|---|
| PRJ-03.E01 | header | link | Projects | navigate | — | PRJ-01 |
| PRJ-03.E02 | project | text input `title` | Title * | required, ≤ 255 | — | — |
| PRJ-03.E03 | project | textarea `description` | Description | ≤ 2048 | — | — |
| PRJ-03.E04 | project | text input `version` | Version | ≤ 255 | — | — |
| PRJ-03.E05 | target ontology | text input | Title | as PRJ-02.E05 | — | — |
| PRJ-03.E06 | target ontology | textarea | Description | as PRJ-02.E06 | — | — |
| PRJ-03.E07 | target ontology | text input | Version | as PRJ-02.E07 | — | — |
| PRJ-03.E08 | target ontology | text input | URI | as PRJ-02.E08 | — | — |
| PRJ-03.E09 | source schema | text input | Title | as PRJ-02.E09 | — | — |
| PRJ-03.E10 | source schema | textarea | Description | as PRJ-02.E10 | — | — |
| PRJ-03.E11 | source schema | text input | Version | as PRJ-02.E11 | — | — |
| PRJ-03.E12 | source schema | select `#ssType` | Type | as PRJ-02.E12; can be changed after creation | — | — |
| PRJ-03.E13 | buttons | submit `#create_button` | Update | validates, saves all fields, toast "Project Updated", stays on the page | `PATCH /projects/{id}` | — |
| PRJ-03.E14 | buttons | button `#delete_button` | Delete | opens "Delete It?" — "Are you sure you want to delete this project?" (No / Yes); Yes deletes the project record and reloads on `/` | `DELETE /projects/{id}` (`projects-provider.js:64`) | HOME-01 |
| PRJ-03.E15 | buttons | link `#cancel_button` | Cancel | navigate | — | PRJ-01 |

Check: 44 interactive nodes = 16 page + 28 shell.

Detail (phase 3): the default capture lists 44 interactive nodes: 16 page nodes — E01–E11 (11), E12
(2 nodes), E13–E15 (3) — all matched; 28 shell nodes (SHELL-01).

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/PRJ-03.png` | the ZZ capture project loaded in the form |
| delete-confirm | `img/PRJ-03-delete-confirm.png` | "Delete It?" dialog (not confirmed) |
| updated | `img/PRJ-03-updated.png` | description changed and Update clicked: `PATCH` 200, toast "Project Updated", list reloaded (`GET /projects`) |

## Observations

- Same Delete caveats as PRJ-01.E11: only the project record is removed, its data stays behind.
- The page calls React hooks after an early `return` (`edit.js:22`, `:30`), so React logs "change in
  the order of Hooks" and "Expected static flag was missing" on every load (captured console); the
  same pattern is in PRJ-04 (finding, bug).
- Changing the source type after data was imported is allowed and has no effect on that data.
