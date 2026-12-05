# ADM-05 Demo Config

| | |
|---|---|
| Route | `/app/demo-config` |
| Reached from | SHELL-01.E29 "Demo Config" (account menu, admin only) |
| Roles | admin (page redirects others to 404; API requires admin) |
| Source | `mapping_workbench/frontend/src/pages/app/demo-config/index.js:21@6cb1672c`; backend `mapping_workbench/backend/demo/entrypoints/api/routes.py:18@6cb1672c`, `mapping_workbench/backend/demo/services/data.py:31@6cb1672c` |
| Images | `img/ADM-05.png` |
| Capture | [`captures/ADM-05.json`](../../captures/ADM-05.json) |

![ADM-05](../../img/ADM-05.png)

## Purpose

On a demo server, put the database back to the demo starting point.

## Regions

1. **Shell** (SHELL-01).
2. **Title** "Demo Config".
3. **Card** with one button, "Reset Demo Data".

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| ADM-05.E01 | card | button | Reset Demo Data | **no confirmation**: resets the database (below), toast, page reload; disabled while running | `POST /demo/reset` | ADM-05 (reload) |

What the reset does (`demo/services/data.py:31`): deletes the projects "Empty Project" and "Loaded
Project" with their data, then **drops every collection except** users, custom namespaces, the
eForms SDK field pool and the user-tracking collections — so every project, rule, suite, package and
file of every user is gone — and finally re-imports the two demo projects (ontologies, eForms SDK
fields, the demo mapping suite). It runs inside the request, not as a task. The backend refuses it
with 403 unless `DEMO_ENV=1` (`routes.py:21`); this local stack does not set it, so here the button
would only show an error toast.

Check: 29 interactive nodes = 1 page + 28 shell.

Detail (phase 3): the default capture lists 29 interactive nodes: 1 page node (E01, matched) and 28
shell nodes (SHELL-01).

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/ADM-05.png` | the button |

There is no confirmation dialog to capture: one click starts the reset. Not clicked.

## Observations

- **A one-click, unconfirmed button that wipes all data** (when `DEMO_ENV=1`). The page is shown to
  admins on every deployment, demo or not; on a non-demo server it only fails (finding).
- No explanation on the page of what "reset" removes or restores.
