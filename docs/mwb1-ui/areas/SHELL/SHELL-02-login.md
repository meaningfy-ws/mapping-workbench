# SHELL-02 Log in

| | |
|---|---|
| Route | `/auth/jwt/login` (`?returnTo=<path>` when redirected) |
| Reached from | any `/app/**` route without a session (auth guard redirect); SHELL-03.E01 "Log in"; SHELL-01.E30 Logout |
| Roles | anonymous |
| Source | `mapping_workbench/frontend/src/pages/auth/jwt/login.js:1@6cb1672c`; guard `mapping_workbench/frontend/src/guards/auth-guard.js:24@6cb1672c` |
| Images | `img/SHELL-02.png`, `img/SHELL-02-empty-submit.png`, `img/SHELL-02-error.png`, `img/SHELL-02-redirect.png`, `img/SHELL-02-google.png` |

![SHELL-02](../../img/SHELL-02.png)

## Purpose

Sign in with email and password, or with Google.

## Regions

Logo; card "Log in" with the register link, the form, and "Sign in with Google"; floating help and
settings buttons.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| SHELL-02.E01 | top | link | (logo) | navigate home (redirects back here without a session) | — | `/` |
| SHELL-02.E02 | card | link | Register | navigate | — | SHELL-03 |
| SHELL-02.E03 | form | text input `username` | Email | required, valid email, ≤ 255 (`login.js:39`) | — | — |
| SHELL-02.E04 | form | password input `password` | Password | required, ≤ 255 | — | — |
| SHELL-02.E05 | form | checkbox `remember_me` (default on) | Remember me (for 24 hours) | sent with the login | — | — |
| SHELL-02.E06 | form | submit button | Log In | validates, signs in | `POST /auth/jwt/login` | `returnTo` or `/app` |
| SHELL-02.E07 | card | button | Sign in with Google | asks the backend for a Google authorization URL and goes there | `GET /auth/google/authorize` (not observed locally) | Google, then `/auth/callback/google` |
| SHELL-02.E08 | floating | button | (settings) | App Settings drawer (as SHELL-01.E33) | — | drawer |
| SHELL-02.E09 | floating | iframe | (help "?") | help-desk widget | external | — |

Check: 9 interactive nodes = 9 page + 0 shell.

Detail: `captures/SHELL-02.json` lists 9 nodes, one per row above; the page is outside the app
layout (logged out), so it has no shell nodes.

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/SHELL-02.png` | empty form |
| empty-submit | `img/SHELL-02-empty-submit.png` | "Email is required", "Password is required" under the fields |
| error | `img/SHELL-02-error.png` | wrong credentials: the raw API message "Bad Request: LOGIN_BAD_CREDENTIALS" above the button and in a toast (FIND-014) |
| redirect | `img/SHELL-02-redirect.png` | opening `/app/projects` logged out lands here with `?returnTo=%2Fapp%2Fprojects` |
| google | `img/SHELL-02-google.png` | after clicking "Sign in with Google" locally: nothing visible happens, no request reaches the backend (no Google client configured here; cause not confirmed) |

## Observations

- After a successful login the user goes to `returnTo` or `/app`.
- The error text is the backend's error code, not a sentence for users (FIND-014).
