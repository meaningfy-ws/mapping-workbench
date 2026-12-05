# OTH-28, OTH-29 Firebase login and register (template, blocked)

| | |
|---|---|
| Route | `/auth/firebase/login`, `/auth/firebase/register` |
| Reached from | nothing in the app (only each other); `paths.js` has no `firebase` entry — URL only |
| Roles | guest (`GuestGuard`), captured logged out (`--anon`) |
| Source | `mapping_workbench/frontend/src/pages/auth/firebase/login.js:235@6cb1672c`, `mapping_workbench/frontend/src/pages/auth/firebase/register.js:264@6cb1672c` |
| Images | `img/OTH-28.png`, `img/OTH-29.png` |
| Capture | `captures/OTH-28.json`, `captures/OTH-29.json` |

![OTH-28](../../img/OTH-28.png)

## Works? What it shows

No. Guarded by `IssuerGuard issuer={Issuer.Firebase}`; `Issuer.Firebase` is not defined
(`utils/auth.js:1@6cb1672c`), so both render "400: Issuer mismatch, currently using JWT". No API
calls, no page errors.

What it would do: the template's Firebase email/password and Google sign-in and sign-up forms.

| id | route | renders | nodes |
|---|---|---|---|
| OTH-28 | `/auth/firebase/login` | issuer-mismatch error | 1 |
| OTH-29 | `/auth/firebase/register` | same | 2 |

## Active elements

Only the floating settings button and help-desk iframe (as SHELL-01.E33, E43). Ids are given for
OTH-28; OTH-29 has the same elements.

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| OTH-28.E01 | floating | button | (settings) | App Settings drawer (as SHELL-01.E33) | — | drawer |
| OTH-28.E02 | floating | iframe | (help "?") | help-desk widget (as SHELL-01.E43); not in the OTH-28 capture (external load failed) | external | — |

Check: 1 interactive nodes = 1 page + 0 shell. (OTH-28, the help iframe's external load failed in
that capture; OTH-29: 2 = 2 page + 0 shell. `/auth/*` pages have no app layout.)

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/OTH-28.png`, `img/OTH-29.png` | "400: Issuer mismatch, currently using JWT" |

## Observations

- Template leftover (finding: dead-end). No requirement.
