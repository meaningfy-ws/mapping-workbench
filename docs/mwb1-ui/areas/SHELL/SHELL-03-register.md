# SHELL-03 Register

| | |
|---|---|
| Route | `/auth/jwt/register` |
| Reached from | SHELL-02.E02 "Register" |
| Roles | anonymous |
| Source | `mapping_workbench/frontend/src/pages/auth/jwt/register.js:1@6cb1672c` |
| Images | `img/SHELL-03.png` |

![SHELL-03](../../img/SHELL-03.png)

## Purpose

Self-registration of a new user account.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| SHELL-03.E01 | card | link | Log in | navigate | — | SHELL-02 |
| SHELL-03.E02 | form | text input `name` | Username | required, ≤ 255 | — | — |
| SHELL-03.E03 | form | text input `username` | Email | required, valid email, ≤ 255 | — | — |
| SHELL-03.E04 | form | password input | Password | required, 7–255 characters (`register.js:48`) | — | — |
| SHELL-03.E05 | form | checkbox `policy` | I have read the Terms and Conditions | must be checked | — | — |
| SHELL-03.E06 | form | link | Terms and Conditions | `href="#"`: goes nowhere (FIND-015) | — | — |
| SHELL-03.E07 | form | submit button | Register | creates the account and signs in | `POST /auth/register` (via `signUp`) | `returnTo` or `/app` |
| SHELL-03.E08 | top | link | (logo) | navigate home | — | `/` |
| SHELL-03.E09 | floating | button / iframe | settings, help | as on SHELL-02 | — | — |

Check: 10 interactive nodes = 10 page + 0 shell.

Detail: `captures/SHELL-03.json` lists 10 nodes: E01–E08 and the two floating nodes of E09; the
page is outside the app layout (logged out), so it has no shell nodes.

## States

| State | Image | Notes |
|---|---|---|
| default | `img/SHELL-03.png` | empty form |
| validation errors, success | — | not captured: registering creates a user; planned with the non-admin user of phase 0.8 |

## Observations

- Anyone who can reach the page can create an account; whether a new account can see or do
  anything (roles, "unverified" page) is to be checked in ADM with the non-admin user.
- The labels are swapped against the field names: the field `name` is labelled "Username", the
  field `username` is labelled "Email" (the backend uses the email as the login name).
