# PRJ-04 View project

| | |
|---|---|
| Route | `/app/projects/[id]/view` |
| Reached from | PRJ-01.E09 View |
| Roles | any logged-in, verified user |
| Source | `mapping_workbench/frontend/src/pages/app/projects/[id]/view.js:29@6cb1672c`, details `mapping_workbench/frontend/src/sections/app/project/basic-details.js:17@6cb1672c` |
| Images | `img/PRJ-04.png` |
| Capture | [`captures/PRJ-04.json`](../../captures/PRJ-04.json) |

![PRJ-04](../../img/PRJ-04.png)

## Purpose

Read a project's details: title, description, version, source schema and target ontology (fields
explained in PRJ-02).

## Regions

1. **Shell** (SHELL-01).
2. **Back link** "Projects", title (h4), id chip.
3. **Tabs**: one tab, "Details".
4. **Card "Details"**: Title, Description, Version; Source Schema: Title, Description, Version, Type;
   Target Ontology: Title, Description, Version, URI.
5. **Buttons**: Edit, Delete.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| PRJ-04.E01 | header | link | Projects | navigate | — | PRJ-01 |
| PRJ-04.E02 | tabs | tab | Details | the only tab | — | — |
| PRJ-04.E03 | buttons | button | Edit | navigate | — | PRJ-03 |
| PRJ-04.E04 | buttons | button | Delete | **deletes at once, no confirmation**, then goes to the list | `DELETE /projects/{id}` (`basic-details.js:36`) | PRJ-01 |

Check: 32 interactive nodes = 4 page + 28 shell.

Detail (phase 3): the default capture lists 32 interactive nodes: 4 page nodes (E01–E04, all
matched) and 28 shell nodes (SHELL-01).

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/PRJ-04.png` | the ZZ capture project; Type shows the stored code `JSON` |

E04 was not clicked (it deletes without a dialog).

## Observations

- **Delete has no confirmation here**, unlike PRJ-01 and PRJ-03, and it does not clear the session
  project or reload: if the deleted project is the session project, the app keeps pointing at a
  project that no longer exists (finding).
- A single "Details" tab: the tab bar has nothing to switch to.
- Hooks after an early return, as PRJ-03 (`view.js:31`, `:39`).
