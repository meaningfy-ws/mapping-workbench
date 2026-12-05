# OTH-01 Customers list (template, fake data)

| | |
|---|---|
| Route | `/app/customers` |
| Reached from | ADM-02.E01 and ADM-03.E01 "Customers" back links, OTH-02/OTH-03 back links; not in any menu |
| Roles | any logged-in, verified user |
| Source | `mapping_workbench/frontend/src/pages/app/customers/index.js:1@6cb1672c`, table `mapping_workbench/frontend/src/sections/app/customer/customer-list-table.js@6cb1672c`, data `mapping_workbench/frontend/src/api/customers/index.js:8@6cb1672c` |
| Images | `img/OTH-01.png` |
| Capture | [`captures/OTH-01.json`](../../captures/OTH-01.json) |

![OTH-01](../../img/OTH-01.png)

## Works? What it shows

Renders without errors, but it is the UI template's customer demo: ten fake customers
(`@devias.io`) with location, orders and spent amounts, from `api/customers/data.js`. No request
reaches the backend. It is the same page as ADM-01 (users) apart from the heading "Customers" and
the section components (`sections/app/customer/` vs `sections/app/user/`).

## Linked from

`paths.app.customers.*` is used only by the template user/customer sections themselves
(`sections/app/user/customer-list-table.js:169`, `sections/app/customer/customer-list-table.js:158`,
`sections/app/user/customer-edit-form.js:278`) and by the "Customers" back links of ADM-02/03 and
OTH-02/03. No menu or MWB page links here.

## Active elements

Same elements as ADM-01 (E01–E11, with E07a–b and E08a–e), with the same behaviour: Add / Import / Export do nothing; tabs,
search, sort and pagination work on the fake data; row links go to the literal
`/app/customers/:customerId` (OTH-02) and `/app/customers/:customerId/edit` (OTH-03).

| id | maps to | note |
|---|---|---|
| OTH-01.E01 | ADM-01.E01 | identical |
| OTH-01.E02 | ADM-01.E02 | identical |
| OTH-01.E03 | ADM-01.E03 | identical |
| OTH-01.E04 | ADM-01.E04 | identical |
| OTH-01.E05 | ADM-01.E05 | identical |
| OTH-01.E06 | ADM-01.E06 | identical |
| OTH-01.E07a | ADM-01.E07a | identical |
| OTH-01.E07b | ADM-01.E07b | identical |
| OTH-01.E08a | ADM-01.E08a | identical |
| OTH-01.E08b | ADM-01.E08b | identical |
| OTH-01.E08c | ADM-01.E08c | identical |
| OTH-01.E08d | ADM-01.E08d | identical |
| OTH-01.E08e | ADM-01.E08e | identical |
| OTH-01.E09 | ADM-01.E09 | identical |
| OTH-01.E10 | ADM-01.E10 | identical |
| OTH-01.E11 | ADM-01.E11 | identical |

Check: 63 interactive nodes = 35 page + 28 shell.

Detail (phase 3): 63 interactive nodes: 35 page nodes (as ADM-01, all matched) and 28 shell nodes.

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/OTH-01.png` | five fake customers, "1–5 of 10" |

## Observations

- Template leftover, duplicate of ADM-01 (finding, with ADM-01). Not usable for MWB: no
  requirement derived.
