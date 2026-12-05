# SHELL-09 Google sign-in callback

| | |
|---|---|
| Route | `/auth/callback/google?code=…&state=…` (Google redirects here) |
| Reached from | SHELL-02.E07 "Sign in with Google" → Google → back here; the backend sets this redirect URL (`mapping_workbench/backend/security/entrypoints/api/routes.py:44@6cb1672c`) |
| Roles | guest |
| Source | `mapping_workbench/frontend/src/pages/auth/callback/google/index.js:8@6cb1672c`, `mapping_workbench/frontend/src/api/auth/index.js:82@6cb1672c` |
| Images | `img/SHELL-09.png` |
| Capture | `captures/SHELL-09.json` (opened directly, no Google parameters, `--anon`) |

![SHELL-09](../../img/SHELL-09.png)

## Purpose

Finish a Google sign-in: hand Google's query string to the backend, store the returned token, check
the user is verified and enter the app.

## What it does

No UI of its own (the component renders nothing). On load it calls
`GET /auth/google/callback<query string>`; on success it authenticates, checks verification
(unverified → sign out → OTH-31 `/auth/unverified`), loads the profile and replaces the location with
`/app`; on failure it signs out.

Locally there is no Google client: `GET /auth/google/authorize` returns an authorization URL with an
empty `client_id`, so Google cannot redirect back. Opened directly, the page calls
`GET /api/v1/auth/google/callback` → **400** "Bad Request", then `signOut` →
`POST /api/v1/auth/jwt/logout` → **401** (no session), and `signOut` rethrows it as an uncaught
`HTTPException` (`mapping_workbench/frontend/src/api/app/index.js:263@6cb1672c`): the dev overlay
shows "AxiosError: Unauthorized"; behind it the page stays blank, with no message and no way back to
the login page.

## Active elements

None of its own: the settings button and help-desk iframe float over the blank page (as SHELL-01.E33,
E43).

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| SHELL-09.E01 | floating | button | (settings) | App Settings drawer (as SHELL-01.E33) | — | drawer |
| SHELL-09.E02 | floating | iframe | (help "?") | help-desk widget (as SHELL-01.E43) | external | — |

Check: 2 interactive nodes = 2 page + 0 shell. (Floating settings button and help iframe; `/auth/*`
pages have no app layout.)

## States

| State | Image | What it shows |
|---|---|---|
| default (no Google client, no parameters) | `img/SHELL-09.png` | blank page; dev overlay with the unhandled 401 from the logout call |
| success | not reachable locally | — |

## Observations

- A failed Google callback leaves the user on a blank page: the failure path signs out an
  anonymous session, which itself fails (finding: bug).
