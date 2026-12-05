# OTH-08 … OTH-20 Component gallery (template pages, broken)

| | |
|---|---|
| Route | `/components` and 12 sub-pages (table below) |
| Reached from | nothing in the app. The only links are inside the gallery itself (`layouts/components/layout.js:51`, `pages/components/index.js:25`) and the unused template hero `sections/home/home-hero.js:117`; `paths.components` does not exist in `paths.js` — URL only |
| Roles | none (no auth guard; captured logged in as admin) |
| Source | `mapping_workbench/frontend/src/pages/components/**@6cb1672c` (Devias Material Kit Pro gallery), layout `mapping_workbench/frontend/src/layouts/components/layout.js:1@6cb1672c` |
| Images | `img/OTH-08.png` … `img/OTH-20.png` (all the same error overlay) |
| Capture | `captures/OTH-08.json` … `captures/OTH-20.json` |

![OTH-08](../../img/OTH-08.png)

## Works? What it shows

No. Every page crashes on render with "Objects are not valid as a React child (found: object with
keys {page})" (2 page errors each, shown in the Next.js dev overlay; a production build would show a
blank page). Cause: every page declares `Page.getLayout = (page) => ( {page} );`, which returns the
object `{page}` instead of the element (e.g. `pages/components/buttons.js:60@6cb1672c`, called by
`pages/_app.js:43@6cb1672c`). Behind it a second defect waits: the pages and their layout use
`paths.components.*`, which `paths.js` does not define, so they would throw next.

What it would do: the template's UI kit showcase (MUI previews of buttons, charts, colours, lists,
tables, forms, inputs, modals, typography) — no MWB function, no API call besides the app's
`GET /users/me`.

| id | route | source (`getLayout`) | renders | console |
|---|---|---|---|---|
| OTH-08 | `/components` | `pages/components/index.js:268` | no, React child error | 1 error, 1 JSD-widget warning |
| OTH-09 | `/components/buttons` | `buttons.js:60` | no, same | same |
| OTH-10 | `/components/charts` | `charts.js:110` | no, same | same |
| OTH-11 | `/components/colors` | `colors.js:55` | no, same | same |
| OTH-12 | `/components/data-display/detail-lists` | `data-display/detail-lists.js:85` | no, same | same |
| OTH-13 | `/components/data-display/quick-stats` | `data-display/quick-stats.js:90` | no, same | same |
| OTH-14 | `/components/data-display/tables` | `data-display/tables.js:100` | no, same | same |
| OTH-15 | `/components/forms` | `forms.js:125` | no, same | 1 error |
| OTH-16 | `/components/inputs` | `inputs.js:70` | no, same | 1 error, 1 warning |
| OTH-17 | `/components/lists/grid-lists` | `lists/grid-lists.js:75` | no, same | same |
| OTH-18 | `/components/lists/grouped-lists` | `lists/grouped-lists.js:100` | no, same | same |
| OTH-19 | `/components/modals` | `modals.js:95` | no, same | same |
| OTH-20 | `/components/typography` | `typography.js:35` | no, same | same |

## Active elements

None of the page's own: the overlay hides everything. The one node in each capture is the help-desk
iframe (as SHELL-01.E43), injected by `_document.js`, outside React. The id is given for OTH-08;
OTH-09..20 have the same node.

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| OTH-08.E01 | floating | iframe | (help "?") | help-desk widget (as SHELL-01.E43) | external | — |

Check: 1 interactive nodes = 1 page + 0 shell. (Each of OTH-08 … OTH-20; the node is the floating
help-desk iframe; these pages do not use the app layout, so no SHELL-01 nodes, and the crash removes
the settings button.)

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/OTH-08.png` … `img/OTH-20.png` | Next.js "Unhandled Runtime Error" overlay, 1 of 2 errors |

## Observations

- Template leftover, dead and broken (finding: dead-end). No requirement derived.
