# OTH-26, OTH-27 Auth0 login and callback (template, blocked)

| | |
|---|---|
| Route | `/auth/auth0/login`, `/auth/auth0/callback` |
| Reached from | nothing: `paths.auth.auth0.login` (`paths.js:9`) is used only by `guards/auth-guard.js:11`, for the Auth0 issuer, which is not active — URL only |
| Roles | guest (`GuestGuard`), captured logged out (`--anon`) |
| Source | `mapping_workbench/frontend/src/pages/auth/auth0/login.js:28@6cb1672c`, `mapping_workbench/frontend/src/pages/auth/auth0/callback.js:52@6cb1672c`, provider `mapping_workbench/frontend/src/contexts/auth/auth0/auth-provider.js:10@6cb1672c` (not mounted) |
| Images | `img/OTH-26.png`, `img/OTH-27.png` |
| Capture | `captures/OTH-26.json`, `captures/OTH-27.json` |

![OTH-26](../../img/OTH-26.png)

## Works? What it shows

No. Both pages render "400: Issuer mismatch, currently using JWT": `_app.js` mounts the JWT auth
provider, the guard expects `Issuer.Auth0`. No API calls, no page errors.

What it would do: login redirects to Auth0's hosted login (`loginWithRedirect`, return to `/app`);
callback handles Auth0's redirect and enters the app. The Auth0 provider builds its redirect URI from
`paths.auth.auth0.callback`, which `paths.js` does not define (`auth-provider.js:15`), so it would
send `…/undefined` even if enabled.

| id | route | renders | nodes |
|---|---|---|---|
| OTH-26 | `/auth/auth0/login` | issuer-mismatch error | 1 |
| OTH-27 | `/auth/auth0/callback` | same | 2 |

## Active elements

Only the floating settings button and help-desk iframe (as SHELL-01.E33, E43). Ids are given for
OTH-26; OTH-27 has the same elements.

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| OTH-26.E01 | floating | button | (settings) | App Settings drawer (as SHELL-01.E33) | — | drawer |
| OTH-26.E02 | floating | iframe | (help "?") | help-desk widget (as SHELL-01.E43); not in the OTH-26 capture (external load failed) | external | — |

Check: 1 interactive nodes = 1 page + 0 shell. (OTH-26, the help iframe's external load failed in
that capture; OTH-27: 2 = 2 page + 0 shell. `/auth/*` pages have no app layout.)

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/OTH-26.png`, `img/OTH-27.png` | "400: Issuer mismatch, currently using JWT" |

## Observations

- Template leftover for a provider MWB does not use (finding: dead-end). No requirement.
