# ADM-04 Authorization (users and roles)

| | |
|---|---|
| Route | `/app/authorization` |
| Reached from | SHELL-01.E28 "Authorization" (account menu, admin only) |
| Roles | admin (superuser or role `admin`) — enforced by the API; the page's own redirect did not fire for a plain user (see States) |
| Source | `mapping_workbench/frontend/src/pages/app/authorization/index.js:183@6cb1672c`, table `mapping_workbench/frontend/src/sections/app/authorization/authorization-table.js:77@6cb1672c`, API client `mapping_workbench/frontend/src/api/authorization/index.js:5@6cb1672c`; backend `mapping_workbench/backend/user/entrypoints/api/routes.py:63@6cb1672c` |
| Images | `img/ADM-04.png`, `img/ADM-04-search.png`, `img/ADM-04-role-menu.png`, `img/ADM-04-authorized.png`, `img/ADM-04-newuser-landing.png`, `img/ADM-04-newuser-login.png`, `img/ADM-04-newuser-home.png`, `img/ADM-04-newuser-account-menu.png`, `img/ADM-04-newuser-projects.png`, `img/ADM-04-newuser-authorization.png` |
| Capture | [`captures/ADM-04.json`](../../captures/ADM-04.json) |

![ADM-04](../../img/ADM-04.png)

## Purpose

The real user administration of MWB: list the registered users, let a new user in (authorize) or
lock one out, and give a user the role admin, user or api.

## Users, roles and authorization (backend)

A user record (`mapping_workbench/backend/user/models/user.py:37@6cb1672c`) has email, name,
`is_active` (default true), `is_verified` (default **false**), `is_superuser`, `roles` (default
`[user]`; values `admin`, `user`, `api`, `user.py:31`) and per-user settings (session project, app
display settings). Every API call except auth requires an active **and verified** user
(`security/services/user_manager.py:78`); admin calls require superuser or role `admin` (`:82`).

"Authorized" on this page means active and verified (`api/security/index.js:26`); ticking it calls
`POST /users/authorize`, which activates and verifies the user; unticking calls
`POST /users/unauthorize`, which deactivates and unverifies (`user/entrypoints/api/routes.py:69`,
`:83`). The role `api` marks technical accounts (their logins are not tracked,
`user_manager.py:40`).

## Regions

1. **Shell** (SHELL-01).
2. **Title** "Authorization".
3. **Search box** "Search customers".
4. **Table**: Name (name and email), Is_Authorized (checkbox), Type (role select).
5. **Pagination**: rows per page (default 5), first/previous/page/next/last.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| ADM-04.E01 | search | text input | Search customers | filters by name or email (client side) when Enter is pressed | — | — |
| ADM-04.E02 | table head | sort header | Name | sorts by email (client side) | — | — |
| ADM-04.E03 | row | checkbox | Is_Authorized | tick: authorize (activate + verify); untick: unauthorize (deactivate + unverify); no confirmation. Disabled for the logged-in user and for superusers | `POST /users/authorize` / `POST /users/unauthorize` body `{ids:[id]}` | — |
| ADM-04.E04a | row | select | Type (row showing `admin`) | sets the user's only role: admin, user or api; disabled for the logged-in user and superusers (disabled in the capture) | `POST /users/update_roles` body `{ids:[id], roles:[role]}` | `img/ADM-04-role-menu.png` |
| ADM-04.E04b | row | select | Type (row showing `user`) | as E04a (enabled in the capture) | `POST /users/update_roles` body `{ids:[id], roles:[role]}` | `img/ADM-04-role-menu.png` |
| ADM-04.E05 | pagination | select + icon buttons | rows per page (5/10/25/50/All); first / previous / page / next / last | client-side paging | — | — |
| ADM-04.E06 | table | scroll region | (table, "scrollable content") | scrolls the table | — | — |

Load calls: `GET /users?page=0` (all users), `GET /users/roles/values`.

Check: 43 interactive nodes = 15 page + 28 shell.

Detail (phase 3): the default capture lists 43 interactive nodes: 15 page nodes — E01, table region
(1), E02, E03 (2 rows), E04 (2 rows × 2 nodes), E05 (6) — all matched; 28 shell nodes (SHELL-01).

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/ADM-04.png` | admin (authorized, admin, both disabled) and "ZZ capture user" (not authorized, user) |
| search | `img/ADM-04-search.png` | "zz" applied: one row |
| role-menu | `img/ADM-04-role-menu.png` | Type list on the ZZ row: admin, user, api (not changed) |
| authorized | `img/ADM-04-authorized.png` | ZZ ticked: `POST /users/authorize` 200; the user is now active and verified |
| newuser-landing | `img/ADM-04-newuser-landing.png` | (logged out) right after registering on SHELL-03: `POST /auth/register` 201, the app goes to `/app` and shows an empty page — no session was opened |
| newuser-login | `img/ADM-04-newuser-login.png` | the new user logs in before being authorized: login succeeds, `GET /users/check/verified`, then logout and the page `/auth/unverified` "You account is being verified! … once your accound is verified." with "Back to Home" |
| newuser-home | `img/ADM-04-newuser-home.png` | after authorization: the user lands on HOME-01; with no session project the side menu shows only Home and no stepper |
| newuser-account-menu | `img/ADM-04-newuser-account-menu.png` | account menu of a plain user: email, Profile (disabled), Logout — no Project Setup, Authorization or Demo Config |
| newuser-projects | `img/ADM-04-newuser-projects.png` | the plain user opens `/app/projects` by URL: all projects, Add, and every row action (Select, Cleanup, View, Edit, Delete) |
| newuser-authorization | `img/ADM-04-newuser-authorization.png` | the plain user opens `/app/authorization`: the page stays (no redirect to 404 observed), the table is empty, `GET /users` and `GET /users/roles/values` answer 403 |

## What a new user sees and may do

1. Registers on SHELL-03 and lands on an empty `/app` page: registration does not log them in.
2. Logging in before an admin acts leads to `/auth/unverified`; there is no e-mail or notice to the
   admin — someone must open this page and tick the user.
3. Once authorized, the user sees the home guide and a side menu with Home only, until they pick or
   create a project from the project switcher; they then get the full menu and stepper.
4. The user can do everything a project member can: the backend checks only "active and verified"
   for projects and all project data, so a plain user can open, edit, clean up or delete any
   project (by URL, `img/ADM-04-newuser-projects.png`). Only user administration, demo reset,
   tracking and validation comments are admin only (REQ-API-003).

## Observations

- Authorize/unauthorize updates the row before the API answers and does not catch errors (the
  `try` wraps a promise that is not awaited, `authorization/index.js:146`), so a failed call leaves
  the checkbox showing the wrong state (finding, bug).
- The register → unverified flow has no notification; "You account" / "accound" typos on
  `/auth/unverified` (finding, cosmetic; page owned by SHELL/OTH-31).
- Leftover template naming: search placeholder "Search customers", components `CustomerListTable`,
  select `label="Age"` and `labelId="demo-select-small-label"` (`authorization-table.js:112`).
- Column header "Is_Authorized" shows the code name.
- A user can have several roles in the backend, but the page shows and sets only the first.
- No delete, no create, no edit of name/email here; the backend has `PATCH/DELETE /users/{id}`
  (superuser) but no screen uses them.
- The admin menu links exist only in the account menu; the "Users" page (ADM-01) is not this page.
