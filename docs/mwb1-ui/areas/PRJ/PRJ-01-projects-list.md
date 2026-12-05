# PRJ-01 Projects list

| | |
|---|---|
| Route | `/app/projects` |
| Reached from | SHELL-01.E24 "View Projects" (project menu, admin only); PRJ-03/PRJ-04 back link "Projects"; PRJ-02.E19 / PRJ-03.E15 Cancel; PRJ-04.E04 Delete (after delete) |
| Roles | any logged-in, verified user (the menu entry is admin only, but the route and the API are open to every user: see Observations) |
| Source | `mapping_workbench/frontend/src/pages/app/projects/index.js:22@6cb1672c`, table `mapping_workbench/frontend/src/sections/app/project/list-table.js:36@6cb1672c`, actions `mapping_workbench/frontend/src/contexts/projects/projects-provider.js:42@6cb1672c` |
| Images | `img/PRJ-01.png`, `img/PRJ-01-expanded.png`, `img/PRJ-01-actions.png`, `img/PRJ-01-delete-confirm.png`, `img/PRJ-01-search.png` |
| Capture | [`captures/PRJ-01.json`](../../captures/PRJ-01.json) |

![PRJ-01](../../img/PRJ-01.png)

## Purpose

See every project, open one, create a new one, and pick the project to work in (the *session
project*: every other page of the app shows the data of that one project).

## Regions

1. **Shell** (SHELL-01).
2. **Title and breadcrumb**: "Projects", App › Projects.
3. **Toolbar**: search box ("Search by Project Title"), **Add** button.
4. **Table**: expand chevron, Title, Description, Version, Created, row action menu (⋯). The session
   project's title is shown as a green pill. The expanded row shows the project's source schema and
   target ontology.
5. **Pagination**: rows per page (5, 10, 25, 50, All; default 25), first/previous/page/next/last.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| PRJ-01.E01 | title | link | App (breadcrumb) | navigate | — | `/` (HOME-01) |
| PRJ-01.E02 | toolbar | icon button + text input | (search) "Search by Project Title" | filters the loaded list on title and description, client side; Enter or the icon applies it, × clears | — (no request; `index.js:24`) | — |
| PRJ-01.E03 | toolbar | link button `#add_button` | Add | navigate | — | PRJ-02 |
| PRJ-01.E04 | table head | sort header | Title / Description / Version / Created | sorts the loaded list, toggles asc/desc (client side) | — | — |
| PRJ-01.E05 | row | icon button | (chevron) | expands the row: Source Schema (title, description, version, type) and Target Ontology (title, description, version, URI) | — | `img/PRJ-01-expanded.png` |
| PRJ-01.E06 | row | icon button `#actions-menu-button` | ⋯ (tooltip "Actions") | opens the row action menu (E07–E11) | — | menu |
| PRJ-01.E07 | row menu | menu item `#select_button` | Select | makes this project the session project of the user (server side), then reloads on `/` | `POST /users/set_project_for_current_user_session` (`projects-provider.js:42`) | HOME-01 |
| PRJ-01.E08 | row menu | menu item `#cleanup_button` | Cleanup | **no confirmation**: starts a background task that deletes every test data suite, SHACL suite, SPARQL suite and resource collection of the project that is not assigned to any of its mapping packages (with their files) | `POST /projects/{id}/cleanup` → task (`projects-provider.js:52`; `backend/project/services/data.py:52`) | toast "… successfully started." |
| PRJ-01.E09 | row menu | menu item `#view_button` | View | navigate | — | PRJ-04 |
| PRJ-01.E10 | row menu | menu item `#edit_button` | Edit | navigate | — | PRJ-03 |
| PRJ-01.E11 | row menu | menu item `#delete_button` | Delete | opens "Delete It?" (No / Yes); Yes deletes the project record, clears the browser's stored session project and reloads on `/` | `DELETE /projects/{id}` (`projects-provider.js:64`) | HOME-01 |
| PRJ-01.E12 | pagination | select | rows per page (5/10/25/50/All) | client-side paging | — | — |
| PRJ-01.E13 | pagination | icon buttons | first / previous / page n / next / last | client-side paging | — | — |

Check: 47 interactive nodes = 19 page + 28 shell.

Detail (phase 3): the default capture lists 47 interactive nodes: 19 page nodes — E01, E02 (2 nodes:
icon + input), E03, E04 (4 headers), E05 and E06 on 2 rows (4 nodes), the table scroll region (1),
E12, E13 (5 nodes) — all matched; 28 shell nodes (SHELL-01). The row menu adds 5 nodes (E07–E11,
`captures/PRJ-01-actions.json`).

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/PRJ-01.png` | two projects: "eForms SDK 1.13 (local)" (session project, green pill) and "ZZ capture project" |
| expanded | `img/PRJ-01-expanded.png` | the real project expanded: Source Schema "eForms SDK", version 1.13, type `JSON`; Target Ontology empty (the project has none) |
| actions | `img/PRJ-01-actions.png` | the row menu: Select, Cleanup, View, Edit, Delete |
| delete-confirm | `img/PRJ-01-delete-confirm.png` | "Delete It?" — "Are you sure you want to delete it?", No / Yes (opened on the ZZ row; not confirmed) |
| search | `img/PRJ-01-search.png` | "ZZ" typed and applied: one row; no request is made |

API calls on load: `GET /users/me`, `GET /app/settings`, `GET /projects?page=0` (the list comes from
the projects context, loaded once by the shell with `rowsPerPage: -1`; the page itself makes no call).

## Observations

- **Cleanup runs without confirmation** and deletes data (unassigned suites and collections) as soon
  as it is clicked (finding). Delete asks for confirmation, Cleanup does not.
- **Delete leaves the project's data behind**: the backend deletes only the project record
  (`backend/project/services/api.py:70`, `# TODO: remove all project resources`), so its fields,
  rules, suites and packages stay in the database as orphans (finding).
- Deleting *any* project clears the browser's stored session project, even when the deleted project
  was not the session project (`projects-provider.js:68`); the server-side session project is kept.
- The menu link to this page is admin only (SHELL-01.E24), but the page and `GET/POST/PATCH/DELETE
  /projects` are open to any verified user: a plain user opening `/app/projects` sees all projects
  with Select, Cleanup, Edit and Delete (`img/ADM-04-newuser-projects.png`) (finding).
- The search box says "Search by Project Title" but also matches the description.
- The type shown in the expanded row is the stored code (`JSON`), while the form labels the same
  value "XML (eForms)" (see PRJ-02).
