# ADM-06 Account (template, not connected)

| | |
|---|---|
| Route | `/app/account` |
| Reached from | SHELL-01.E26 "Profile" — **always disabled**; URL only |
| Roles | any logged-in, verified user |
| Source | `mapping_workbench/frontend/src/pages/app/account/index.js:27@6cb1672c`, sections `mapping_workbench/frontend/src/sections/app/account/` |
| Images | `img/ADM-06.png`, `img/ADM-06-team.png`, `img/ADM-06-notifications.png`, `img/ADM-06-security.png` |
| Capture | [`captures/ADM-06.json`](../../captures/ADM-06.json) |

![ADM-06](../../img/ADM-06.png)

## Purpose

As built: none. The UI template's account settings page. The user object is hard-coded empty
(`index.js:28`, `const user = {}`), team members, login history and the password are sample data,
and no element calls the API.

## Regions

Title "Account"; tabs General / Team / Notifications / Security; the tab content.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| ADM-06.E01 | tabs | tabs | General / Team / Notifications / Security | switch tab | — | states below |
| ADM-06.E02 | General | button | Change (avatar) | nothing | — | — |
| ADM-06.E03 | General | text input + button | Full Name, Save | empty field (the real name is not loaded); Save does nothing | — | — |
| ADM-06.E04 | General | text input (disabled) + button | Email Address *, Edit | empty; Edit enables the field; nothing is saved | — | — |
| ADM-06.E05 | General | switches | Make Contact Info Public; Available to hire | local only | — | — |
| ADM-06.E06 | General | button | Delete account | nothing | — | — |
| ADM-06.E07 | Team | email input + button | Email address, Send Invite | nothing | — | — |
| ADM-06.E08 | Team | icon buttons | (row menu) on two sample members (Cao Yu, Siegbert Gottfried, `@devias.io`) | nothing | — | — |
| ADM-06.E09 | Notifications | switches | three e-mail/phone notification switches | local only | — | — |
| ADM-06.E10 | Security | password input (disabled) + button | Password (sample "Thebestpasswordever123#"), Edit | local only | — | — |
| ADM-06.E11 | Security | buttons | Set Up (authenticator app), Set Up (text message) | nothing | — | — |

Check: 40 interactive nodes = 12 page + 28 shell.

Detail (phase 3): default capture 40 interactive nodes: 12 page nodes — E01 (4 tabs), E02, E03 (2),
E04 (2), E05 (2), E06 — all matched; 28 shell nodes. Team 9, Notifications 7, Security 9 page nodes
(4 tabs + E07–E08, E09, E10–E11 and the login-history table region).

## States

| State | Image | What it shows |
|---|---|---|
| default (General) | `img/ADM-06.png` | empty name and email, sample switches, Delete account |
| team | `img/ADM-06-team.png` | invite box and two sample members |
| notifications | `img/ADM-06-notifications.png` | three switches |
| security | `img/ADM-06-security.png` | sample password, two-factor "Set Up" cards, sample login history (IP 95.130.17.84, "Chrome, Mac OS 10.15.7") |

## Observations

- The menu entry is disabled on purpose, but the route stays reachable and shows fake data,
  including a sample password in a (masked) field and a sample login history (finding, half-built).
- There is no screen where a user can see or change their own name, e-mail or password, although
  the API offers `PATCH /users/me` (REQ-API-013) and password reset.
