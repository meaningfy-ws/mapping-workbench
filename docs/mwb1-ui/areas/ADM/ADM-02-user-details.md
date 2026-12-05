# ADM-02 User details (template, fake data)

| | |
|---|---|
| Route | `/app/users/[customerId]` (any value; the id is ignored) |
| Reached from | nothing in the UI (ADM-01 rows lead to OTH-02, not here) — URL only |
| Roles | any logged-in, verified user |
| Source | `mapping_workbench/frontend/src/pages/app/users/[customerId]/index.js:40@6cb1672c`; data `mapping_workbench/frontend/src/api/customers/index.js:68@6cb1672c` |
| Images | `img/ADM-02.png` |
| Capture | [`captures/ADM-02.json`](../../captures/ADM-02.json) |

![ADM-02](../../img/ADM-02.png)

## Purpose

As built: none. The template's customer detail page: the fake customer "miron.vitold@devias.io" with
Basic Details, Payment, Emails, Data Management cards and Invoices/Logs tabs. `getCustomer()` ignores
the id and returns the same fake record for any URL. Byte-for-byte the same page as OTH-02 apart from
formatting.

## Regions

Back link "Customers"; avatar, email, user_id chip; Edit, Actions; tabs Details / Invoices / Logs;
cards Basic Details (with Reset Password), Payment (Create Invoice, Resend Due Invoices), Emails
(template select, Send email, sent-mail table), Data Management (Delete Account).

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| ADM-02.E01 | header | link | Customers | navigate | — | OTH-01 |
| ADM-02.E02 | header | link | Edit | navigate to the literal `/app/customers/:customerId/edit` | — | OTH-03 |
| ADM-02.E03 | header | button | Actions | nothing (no menu) | — | — |
| ADM-02.E04 | tabs | tabs | Details / Invoices / Logs | switch to the fake invoices and logs | — | — |
| ADM-02.E05a | Payment | button | Create Invoice | nothing | — | — |
| ADM-02.E05b | Payment | button | Resend Due Invoices | nothing | — | — |
| ADM-02.E06 | Basic Details | button | Reset Password | nothing | — | — |
| ADM-02.E07a | Emails | select | (Resend last invoice / Send password reset / Send verification) | nothing | — | — |
| ADM-02.E07b | Emails | button | Send email | nothing | — | — |
| ADM-02.E08 | Data Management | button | Delete Account | nothing | — | — |

Check: 40 interactive nodes = 12 page + 28 shell.

Detail (phase 3): 40 interactive nodes: 12 page nodes — E01–E03, E04 (3), E05 (2), E06, E07 (2),
E08 — all matched; 28 shell nodes (SHELL-01).

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/ADM-02.png` | the fake customer, Details tab |

## Observations

- Template leftover with fake personal and payment data inside the authenticated app (finding,
  together with ADM-01).
