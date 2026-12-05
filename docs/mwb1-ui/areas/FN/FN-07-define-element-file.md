# FN-07 Define an element from a given sample file

| | |
|---|---|
| Route | `/app/fields-and-nodes/develop/[id]` (`id` = a **test data file** id, not an element id) |
| Reached from | no link in the application (`paths.app.fields_and_nodes.develop.id` is defined in `paths.js:205` but used nowhere); only by typing the URL |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/fields-and-nodes/develop/[id]/index.js:35@6cb1672c` (a copy of FN-06 with a preselected file) |
| Images | `img/FN-07.png` |
| Capture | [`captures/FN-07.json`](../../captures/FN-07.json) (opened with test data file `6b140ba4eb687b428af7deae`, `pin-buyer_24_published.xml`) |

![FN-07](../../img/FN-07.png)

## Purpose

The same as FN-06, with the sample file given in the URL so the page opens on it (for example from a
test data file). As built, nothing links here.

## Regions

As FN-06, without the Type select; no tab is highlighted.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| FN-07.E01 | tabs | tab | Overview | navigate | — | FN-01 |
| FN-07.E02 | tabs | tab | Tree View | navigate | — | FN-08 |
| FN-07.E03 | tabs | tab | Define | navigate (not shown as current) | — | FN-06 |
| FN-07.E04 | left | select | Select File | preselected with the file from the URL when it belongs to the project (`index.js:54`); otherwise empty | `GET /test_data_suites/file_resources_struct_tree?project=…`, `GET /test_data_suites/file_resources/{id}/content` | — |
| FN-07.E05 | left | clickable spans | (XML tags and attributes) | as FN-06.E05, but does not set Type | — | — |
| FN-07.E06 | form | text input `id` | Id * | required, ≤ 255 | — | — |
| FN-07.E07 | form | text input `label` | Label * | required, ≤ 255 | — | — |
| FN-07.E08 | form | textarea `absolute_xpath` | Absolute xPath * | required, ≤ 255 | — | — |
| FN-07.E09 | form | autocomplete (+ Open) | Parent Node | as FN-06.E09 | — | — |
| FN-07.E10 | form | text input (disabled) | Relative XPath | as FN-06.E10 | — | — |
| FN-07.E11 | form | accordion | Nodes found: n | as FN-06.E12 | — | — |
| FN-07.E12 | actions | submit button | Save | saves without `element_type`, so the backend default **field** applies even for a node (`index.js:141`) | `POST /fields_registry/elements?project_id=…` (not run) | FN-07 |
| FN-07.E13 | actions | button | Clear | resets the form | — | — |

Check: 42 interactive nodes = 14 page + 28 shell.

Detail (phase 3): 42 interactive nodes: 14 page nodes (3 tabs, file select and its hidden input,
Id, Label, Absolute xPath, Parent Node input and Open, Relative XPath, Nodes found, Save, Clear;
matched to E01–E04, E06–E13) and 28 shell nodes (SHELL-01). E05 is not captured (spans without role).

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/FN-07.png` | the file preselected and shown; form empty; no tab selected; Next.js error badge (console errors) |

Other states are those of FN-06.

## Observations

- Orphan route: no link leads here (finding, dead end).
- MUI logs "The `value` provided to the Tabs component is invalid … `/app/fields-and-nodes/develop/[id]`"
  nine times, because the tabs match on the route pattern (`sections/app/elements-definition/index.js:23`).
- No Type field: a node defined here is saved as a field (finding).
- Leftover `console.log` of all test data ids on load (`index.js:53`).
