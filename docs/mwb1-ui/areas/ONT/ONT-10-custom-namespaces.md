# ONT-10 Custom namespaces

| | |
|---|---|
| Route | `/app/ontology-namespaces-custom` |
| Reached from | no link to the route itself; its content is embedded on the right of ONT-06. The route is opened by ONT-11.E04 "Cancel", ONT-12.E01 back link and ONT-12.E04 "Cancel" |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/ontology-namespaces-custom/index.js:19@6cb1672c`; table `sections/app/ontology-namespace-custom/list-table.js:20@6cb1672c`; API `src/api/ontology-namespaces-custom/index.js:3@6cb1672c`; backend `ontology/entrypoints/api/routes.py:137-211@6cb1672c`, model `ontology/models/namespace.py:61-93@6cb1672c` |
| Images | [`img/ONT-10.png`](../../img/ONT-10.png) (empty), `ONT-10-row-actions.png`, `ONT-10-deleted.png` |
| Capture | [`captures/ONT-10.json`](../../captures/ONT-10.json) and one per state |

![ONT-10](../../img/ONT-10.png)

## Purpose

Keep extra prefix → IRI pairs that terms discovery adds to the project's namespaces, for prefixes
the ontology files do not declare (for example `epo`, used by CM rules). Custom namespaces are
**global**: they have no project and are added to every project at its next discovery
(`terms.py:145-150`, `namespaces.py:79-80`).

## Regions

Title "Custom Namespaces"; search and "Add"; table Prefix, URI, row menu; pagination. No Source &
Target tabs (unlike ONT-06).

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| ONT-10.E01 | toolbar | icon button + text input | (search) / Search | Enter filters client side on prefix and URI | — | — |
| ONT-10.E02 | toolbar | link button `#add_namespace_button` | + Add | navigate | — | ONT-11 (`index.js:47`) |
| ONT-10.E03a | table | scroll region | (table) | scrolls the table | — | — |
| ONT-10.E03b | table | sort header | PREFIX | client-side sort | — | — |
| ONT-10.E03c | table | sort header | URI | client-side sort | — | — |
| ONT-10.E04 | table | menu button (one per row) | … | opens the row menu: **Delete only** (`api/ontology-namespaces-custom/index.js:12-14`) | — | /row-actions |
| ONT-10.E05 | row menu | menu item | Delete | "Delete It?" No / Yes; Yes deletes, toast "Deleted" | `DELETE /ontology/namespaces_custom/{id}` → 200 | /deleted |
| ONT-10.E06 | pagination | 25 / first / prev / next / last | page through | — | — | — |

No Edit in the row menu: ONT-12 is not reachable from the UI.

## States

| State | Image | What it shows |
|---|---|---|
| default / empty | `img/ONT-10.png` | headers only; no "no data" message; no item count |
| row-actions | `img/ONT-10-row-actions.png` | ZZ row `zzcapture` → `http://example.com/zzcapture#`; menu with Delete |
| deleted | `img/ONT-10-deleted.png` | after Yes: toast "Deleted", the row is gone but the footer still says "Showing 1-1 of 1 items" |

API on load: `GET /ontology/namespaces_custom?page=0` (no project parameter).

## Observations

- Global scope is not visible on the page: a custom namespace created while working on one project
  changes the namespaces of every other project at their next discovery.
- After delete the count is stale (`list-table.js:34-44` calls `onPageChange(0)`, a wrong
  signature, without reloading the store).

## Check

Check: 39 interactive nodes = 11 page + 28 shell.

Default capture (empty): 39 interactive nodes = 11 page nodes (search button + input E01, Add E02,
scroll region + 2 sort headers E03, 5 pagination E06), all matched, + 28 shell nodes (SHELL-01).
