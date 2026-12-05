# SHELL-04 … SHELL-08 Error and placeholder pages

Five static pages with one illustration, a heading, a sentence and a "Back to Home" link. They use
no app shell (no menu, no stepper), only the floating settings and help buttons.

| id | Route | Title (browser tab) | Heading shown | Source | Image |
|---|---|---|---|---|---|
| SHELL-04 | any unknown route, `/404` | (404) | "404: The page you are looking for isn't here" | `mapping_workbench/frontend/src/pages/404.js:1@6cb1672c` | `img/SHELL-04.png` |
| SHELL-05 | `/401` | Error: Authorization Required | 401 page | `mapping_workbench/frontend/src/pages/401.js:1@6cb1672c` | `img/SHELL-05.png` |
| SHELL-06 | `/424` | Error: Not Found | 424 page | `mapping_workbench/frontend/src/pages/424.js:1@6cb1672c` | `img/SHELL-06.png` |
| SHELL-07 | `/500` | Error: Server Error | 500 page | `mapping_workbench/frontend/src/pages/500.js:1@6cb1672c` | `img/SHELL-07.png` |
| SHELL-08 | `/under-construction` | Error: Under Construction | under construction | `mapping_workbench/frontend/src/pages/under-construction.js:1@6cb1672c` | `img/SHELL-08.png` |

## Active elements (each page)

| id | kind | label | does | leads to |
|---|---|---|---|---|
| SHELL-0n.E01 | link | Back to Home | navigate | `/` |
| SHELL-0n.E02 | floating button / iframe | settings, help | as SHELL-01.E33, E43 | — |

## Observations

- The 424 page's tab title says "Not Found" (to be compared with its heading in the image).
- These pages are reached by direct URL; which app flows redirect to 401/424/500 is to be noted
  per area when met.
