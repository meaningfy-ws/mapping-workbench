# ADM-01 Users list (template, fake data)

| | |
|---|---|
| Route | `/app/users` |
| Reached from | nothing in the UI: `paths.app.users` is defined (`mapping_workbench/frontend/src/paths.js:159@6cb1672c`) but no menu, button or link uses it — URL only |
| Roles | any logged-in, verified user (no admin check) |
| Source | `mapping_workbench/frontend/src/pages/app/users/index.js:113@6cb1672c`; data `mapping_workbench/frontend/src/api/customers/index.js:8@6cb1672c` (hard-coded sample data, `api/customers/data.js`) |
| Images | `img/ADM-01.png` |
| Capture | [`captures/ADM-01.json`](../../captures/ADM-01.json) |

![ADM-01](../../img/ADM-01.png)

## Purpose

As built: none. The page is the UI template's "Customer List" renamed "Users". It shows ten fake
customers (Carson Darrin, Fran Perez, … `@devias.io`) with location, orders and money spent, read
from a JavaScript file in the frontend. It makes no request about users and never shows the real
users of MWB (admin, zz-capture). The real user administration is ADM-04.

## Regions

1. **Shell** (SHELL-01).
2. **Header**: "Users", Import, Export, Add.
3. **Filter bar**: tabs All / Accepts Marketing / Prospect / Returning; search "Search customers";
   Sort By (last update newest/oldest, total orders highest/lowest).
4. **Table**: select-all, per row select, avatar + name (link) + email, Location, Orders, Spent,
   actions (edit pencil, view arrow).
5. **Pagination**: rows per page (default 5), previous/next.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| ADM-01.E01 | header | button | Add | nothing (no handler) | — | — |
| ADM-01.E02 | header | button | Import | nothing | — | — |
| ADM-01.E03 | header | button | Export | nothing | — | — |
| ADM-01.E04 | filter | tabs | All / Accepts Marketing / Prospect / Returning | filters the fake data | — | — |
| ADM-01.E05 | filter | text input | Search customers | filters the fake data by name/email on submit | — | — |
| ADM-01.E06 | filter | select `sort` | Sort By | sorts the fake data | — | — |
| ADM-01.E07a | table head | checkbox | (select all) | selects all rows; selecting shows bulk Delete / Edit buttons (no handlers) | — | — |
| ADM-01.E07b | row | checkbox (one per row) | (select row) | selects the row; selecting shows bulk Delete / Edit buttons (no handlers) | — | — |
| ADM-01.E08a | row | link | Carson Darrin (name) | navigate to the literal path `/app/customers/:customerId` | — | OTH-02 |
| ADM-01.E08b | row | link | Fran Perez (name) | as E08a | — | OTH-02 |
| ADM-01.E08c | row | link | Jie Yan Song (name) | as E08a | — | OTH-02 |
| ADM-01.E08d | row | link | Anika Visser (name) | as E08a | — | OTH-02 |
| ADM-01.E08e | row | link | Miron Vitold (name) | as E08a | — | OTH-02 |
| ADM-01.E09 | row | icon link | (pencil) | navigate to `/app/customers/:customerId/edit` | — | OTH-03 |
| ADM-01.E10 | row | icon link | (arrow) | navigate to `/app/customers/:customerId` | — | OTH-02 |
| ADM-01.E11 | pagination | select + icon buttons | rows per page; previous / next | pages the fake data | — | — |

Check: 63 interactive nodes = 35 page + 28 shell.

Detail (phase 3): the default capture lists 63 interactive nodes: 35 page nodes — E01–E03 (3), E04
(4), E05, E06, table region (1), E07 (1 + 5), E08–E10 (5 rows × 3), E11 (4) — all matched; 28 shell
nodes (SHELL-01).

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/ADM-01.png` | five fake customers, "1–5 of 10" |

## Observations

- **Half-built / template leftover**: the page title says Users but everything on it is the
  template's customer demo with fake data; the Seo title is still "Dashboard: Customer List"
  (finding).
- Row links point to `/app/customers/:customerId` with the placeholder not replaced, so every row
  opens the same fake customer (OTH-02) (finding).
- `paths.app.users.view` / `.edit` are declared as `/app/users/[id]/view` and `/app/users/[id]/edit`
  (`paths.js:160`), but the page files are `users/[customerId]/index.js` and `edit.js`: the declared
  view path would 404 (not used anywhere).
