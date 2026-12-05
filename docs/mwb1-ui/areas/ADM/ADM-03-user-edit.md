# ADM-03 User edit (template, fake data)

| | |
|---|---|
| Route | `/app/users/[customerId]/edit` (id ignored) |
| Reached from | nothing in the UI (ADM-01 pencils lead to OTH-03) — URL only |
| Roles | any logged-in, verified user |
| Source | `mapping_workbench/frontend/src/pages/app/users/[customerId]/edit.js:1@6cb1672c`, form `mapping_workbench/frontend/src/sections/app/user/customer-edit-form.js:20@6cb1672c` |
| Images | `img/ADM-03.png` |
| Capture | [`captures/ADM-03.json`](../../captures/ADM-03.json) |

![ADM-03](../../img/ADM-03.png)

## Purpose

As built: none. The template's "Edit Customer" form filled with the fake customer. Update waits half
a second and shows "Customer updated" without sending anything (`customer-edit-form.js:57`,
`// NOTE: Make API request`).

## Active elements

| id | region | kind | label | does / validation | API call | leads to |
|---|---|---|---|---|---|---|
| ADM-03.E01 | header | link | Customers | navigate | — | OTH-01 |
| ADM-03.E02 | form | text input `name` | Full name | required, ≤ 255 | — | — |
| ADM-03.E03 | form | text input `email` | Email address | required, valid email, ≤ 255 | — | — |
| ADM-03.E04a | form | text input `country` | Country | ≤ 255 | — | — |
| ADM-03.E04b | form | text input `state` | State/Region | ≤ 255 | — | — |
| ADM-03.E04c | form | text input `address1` | Address 1 | ≤ 255 | — | — |
| ADM-03.E04d | form | text input `address2` | Address 2 | ≤ 255 | — | — |
| ADM-03.E05 | form | text input `phone` | Phone number | ≤ 15 | — | — |
| ADM-03.E06a | form | switch `isVerified` | Make Contact Info Public (bound to `isVerified`) | none | — | — |
| ADM-03.E06b | form | switch `hasDiscount` | Available to hire (bound to `hasDiscount`) | none | — | — |
| ADM-03.E07 | buttons | submit | Update | fake save: toast "Customer updated" | — (none) | — |
| ADM-03.E08 | buttons | link | Cancel | navigate to the literal `/app/customers/:customerId` | — | OTH-02 |

Check: 40 interactive nodes = 12 page + 28 shell.

Detail (phase 3): 40 interactive nodes: 12 page nodes — E01, E02, E03, E04 (4), E05, E06 (2), E07,
E08 — all matched; 28 shell nodes (SHELL-01).

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/ADM-03.png` | the fake customer in the form |

## Observations

- Pretends to save ("Customer updated") while nothing is stored (finding, with ADM-01).
