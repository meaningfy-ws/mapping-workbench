# OTH-31 Account not verified

| | |
|---|---|
| Route | `/auth/unverified` |
| Reached from | after a sign-in whose user is not verified: `appApi.authWithCheckUserIsVerified` signs out and replaces the location with `paths.accountNotVerified` (`mapping_workbench/frontend/src/api/app/index.js:202@6cb1672c`); used by the Google callback (SHELL-09) and the JWT sign-in (`api/app/index.js:227`) |
| Roles | anyone (no guard, no layout), captured logged out (`--anon`) |
| Source | `mapping_workbench/frontend/src/pages/auth/unverified.js:12@6cb1672c` |
| Images | `img/OTH-31.png` |
| Capture | `captures/OTH-31.json` |

![OTH-31](../../img/OTH-31.png)

## Works? What it shows

Works. A key illustration, "You account is being verified!" and "You will be able to access your
account once your accound is verified." (both typos as built), and a "Back to Home" link. No API
calls, no page errors.

So it is a real MWB state, not a template page: a new user (e.g. registered on SHELL-03) waits here
until an admin verifies them (ADM users list).

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| OTH-31.E01 | content | link | Back to Home | navigate | — | `/` → login (signed out) |
| OTH-31.E02 | floating | button | (settings) | App Settings drawer (as SHELL-01.E33) | — | drawer |
| OTH-31.E03 | floating | iframe | (help "?") | help-desk widget (as SHELL-01.E43) | external | — |

Check: 3 interactive nodes = 3 page + 0 shell. (`/auth/*` pages have no app layout.)

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/OTH-31.png` | message and Back to Home |

## Observations

- Copy errors: "You account", "accound" (finding: cosmetic, `unverified.js:52` and `:59`).
- "Back to Home" leads to `/`, which sends a signed-out user to the login page; there is no
  "contact an admin" hint or way to know when verification happens.
