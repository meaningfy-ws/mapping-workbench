# OTH-21 … OTH-25 Amplify auth pages (template, blocked)

| | |
|---|---|
| Route | `/auth/amplify/login`, `/register`, `/confirm-register`, `/forgot-password`, `/reset-password` |
| Reached from | nothing in the app (only each other, e.g. login ↔ register); `paths.js` has no `amplify` entry — URL only |
| Roles | guest (`GuestGuard`), captured logged out (`--anon`) |
| Source | `mapping_workbench/frontend/src/pages/auth/amplify/login.js:201@6cb1672c` (and `register.js:198`, `confirm-register.js:173`, `forgot-password.js:117`, `reset-password.js:223`), guard `mapping_workbench/frontend/src/guards/issuer-guard.js:9@6cb1672c` |
| Images | `img/OTH-21.png` … `img/OTH-25.png` (identical) |
| Capture | `captures/OTH-21.json` … `captures/OTH-25.json` |

![OTH-21](../../img/OTH-21.png)

## Works? What it shows

No. Each page is wrapped in `<IssuerGuard issuer={Issuer.Amplify}>`, but `Issuer` only defines
`JWT` and `Auth0` (`mapping_workbench/frontend/src/utils/auth.js:1@6cb1672c`), so the guard compares
`undefined` with `JWT` and renders the error "400: Issuer mismatch, currently using JWT". No page
errors, no API calls.

What it would do: the template's AWS Amplify (Cognito) sign-in, sign-up, sign-up confirmation code,
forgot-password and reset-password forms. MWB has no Amplify provider (`_app.js` mounts the JWT
`AuthProvider` only).

| id | route | renders | nodes |
|---|---|---|---|
| OTH-21 | `/auth/amplify/login` | issuer-mismatch error | 2 |
| OTH-22 | `/auth/amplify/register` | same | 2 |
| OTH-23 | `/auth/amplify/confirm-register` | same | 1 |
| OTH-24 | `/auth/amplify/forgot-password` | same | 2 |
| OTH-25 | `/auth/amplify/reset-password` | same | 1 |

Console: one JSD-widget warning, or `net::ERR_NETWORK_CHANGED` resource errors (the help widget's
external files did not load during that capture; environment noise, not the page).

## Active elements

Only the floating controls: settings button (as SHELL-01.E33) and the help-desk iframe (as
SHELL-01.E43, missing where its external load failed). Ids are given for OTH-21; OTH-22..25 have
the same elements.

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| OTH-21.E01 | floating | button | (settings) | App Settings drawer (as SHELL-01.E33) | — | drawer |
| OTH-21.E02 | floating | iframe | (help "?") | help-desk widget (as SHELL-01.E43) | external | — |

Check: 2 interactive nodes = 2 page + 0 shell. (OTH-21, 22, 24; OTH-23 and 25: 1 = 1 page + 0 shell,
the help iframe did not load. `/auth/*` pages have no app layout.)

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/OTH-21.png` … `img/OTH-25.png` | "400: Issuer mismatch, currently using JWT" |

## Observations

- Template leftover; unreachable and blocked by its own guard (finding: dead-end). No requirement.
