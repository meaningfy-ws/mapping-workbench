# Requirements: ADM

Derived from what the admin screens do as built (`6cb1672c`). Only ADM-04 and ADM-05 are connected
to the backend; ADM-01–03 and ADM-06 are template pages with fake data and give no requirement
(noted at the end). Frontend paths relative to `mapping_workbench/frontend/src/`, backend paths to
`mapping_workbench/backend/`.

| id | requirement | trace |
|---|---|---|
| REQ-ADM-001 | A new user's account shall start unverified, and the user shall not reach the application until an administrator authorizes the account; meanwhile a login shall show that the account is awaiting verification. | ADM-04 newuser-login; `user/models/user.py:45@6cb1672c`; `security/services/user_manager.py:78@6cb1672c` |
| REQ-ADM-002 | The system shall let an administrator list all users with name and e-mail, search them by name or e-mail, sort by e-mail and page the list. | ADM-04.E01, E02, E05; API `GET /users` |
| REQ-ADM-003 | The system shall let an administrator authorize a user (activate and verify the account) and withdraw the authorization (deactivate and unverify). | ADM-04.E03; `user/entrypoints/api/routes.py:69@6cb1672c`, `:83` |
| REQ-ADM-004 | The system shall let an administrator give a user one of the roles admin, user or api. | ADM-04.E04a/E04b; API `POST /users/update_roles`, `GET /users/roles/values` |
| REQ-ADM-005 | The system shall prevent administrators from changing their own authorization or role and from changing a superuser's. | ADM-04.E03/E04 disabled; `sections/app/authorization/authorization-table.js:102@6cb1672c` |
| REQ-ADM-006 | User administration shall be available to administrators only (superuser or role admin), in the menu and in the API. | SHELL-01.E28; ADM-04 newuser-authorization (403); `security/services/user_manager.py:82@6cb1672c` |
| REQ-ADM-007 | On a demo deployment only, the system shall let an administrator reset the data to the demo starting point: remove all project data, keep users, custom namespaces, the SDK field pool and tracking, and re-import the two demo projects. | ADM-05.E01; `demo/services/data.py:31@6cb1672c`; `demo/entrypoints/api/routes.py:21@6cb1672c` |
| REQ-ADM-008 | Only administrators shall see the Authorization and Demo Config entries; a plain user's account menu shall show their e-mail and Logout. | ADM-04 newuser-account-menu; `layouts/app/account-button/account-popover.js:124@6cb1672c` |

Not derived (template pages, nothing is stored): the "Users" list, user detail and user edit pages
(ADM-01–03: fake customers, invoices, payments) and the Account page (ADM-06: profile, team invites,
notifications, password, two-factor). The need they hint at — a user managing their own profile and
password — has no working screen (the API has `PATCH /users/me` and password reset).
