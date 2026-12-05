# PKG-06 Mapping package states (stand-alone list, crashes)

| | |
|---|---|
| Route | `/app/mapping-packages/[id]/states` (`id` = package) |
| Reached from | url only: `paths.app.mapping_packages.states.index` is defined (`mapping_workbench/frontend/src/paths.js:107@6cb1672c`) but no screen links to it; the working list of states is PKG-04.E11 |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/mapping-packages/[id]/states/index.js:24@6cb1672c`, table `mapping_workbench/frontend/src/sections/app/mapping-package/state/list-table.js:26@6cb1672c` |
| Images | `img/PKG-06-crash.png` |
| Capture | `captures/PKG-06-crash.json` |

![PKG-06](../../img/PKG-06-crash.png)

## Purpose

Meant as a full-page list of a package's states (title "Mapping Package States", the package id
chip, breadcrumbs App › Mapping Packages › List, a search and the state table with View, Delete and
Export per row). As built it never renders.

## What happens

The page passes `sortField` / `sortDirection` to the state table, which reads `sort.column`
(`state/list-table.js:47`); `sort` is undefined, so the first header throws
`TypeError: Cannot read properties of undefined (reading 'column')` and the whole page is replaced by
the Next.js error overlay (development build) — in a production build, by the generic error page.
No states request is sent (only the shell calls `users/me`, `projects`, `app/settings` appear). The
page also does not pass the package `id` to the table, so its View and Export actions would build
URLs with `undefined` even without the crash (`states/index.js:117`).

The crash does not depend on data: it happens before any state is listed, with or without states.

## Active elements

None reachable. The elements the code would render are those of PKG-04.E12–E18 (search, sortable
headers Title / Description / Version / Created, row menu View / Delete / Export, pagination) plus a
breadcrumb (App, Mapping Packages).

## States

| State | Image | Notes |
|---|---|---|
| crash (default) | `img/PKG-06-crash.png` | Unhandled Runtime Error overlay, "1 of 2 errors"; 8 page errors in the capture |

The default capture is filed as the state `crash` (`captures/PKG-06-crash.json`, 1 interactive node,
the help widget): the app layout never renders, so the page has no SHELL-01 nodes and no default
`Check:` line applies.

## Observations

- Dead end with no entry point; the same list works as the States tab of PKG-04.
- Requirements for listing states are traced to PKG-04, not to this screen.
