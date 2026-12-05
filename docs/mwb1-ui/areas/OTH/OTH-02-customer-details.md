# OTH-02 Customer details (template, fake data)

| | |
|---|---|
| Route | `/app/customers/[customerId]` (any value; ignored) |
| Reached from | ADM-01.E08a–e/E10 and OTH-01 row links (literal `/app/customers/:customerId`); ADM-03.E08 / OTH-03 Cancel |
| Roles | any logged-in, verified user |
| Source | `mapping_workbench/frontend/src/pages/app/customers/[customerId]/index.js:1@6cb1672c` |
| Images | `img/OTH-02.png` |
| Capture | [`captures/OTH-02.json`](../../captures/OTH-02.json) |

![OTH-02](../../img/OTH-02.png)

## Works? What it shows

Renders the fake customer "miron.vitold@devias.io" for any id (Basic Details, Payment, Emails, Data
Management; tabs Invoices and Logs). No backend request. Same page as ADM-02, formatting aside.

## Active elements

| id | maps to | note |
|---|---|---|
| OTH-02.E01 | ADM-02.E01 | identical (back link) |
| OTH-02.E02 | ADM-02.E02 | identical (Edit link) |
| OTH-02.E03 | ADM-02.E03 | identical: does nothing |
| OTH-02.E04 | ADM-02.E04 | identical (tabs) |
| OTH-02.E05a | ADM-02.E05a | identical: does nothing |
| OTH-02.E05b | ADM-02.E05b | identical: does nothing |
| OTH-02.E06 | ADM-02.E06 | identical: does nothing |
| OTH-02.E07a | ADM-02.E07a | identical: does nothing |
| OTH-02.E07b | ADM-02.E07b | identical: does nothing |
| OTH-02.E08 | ADM-02.E08 | identical: does nothing |

Check: 40 interactive nodes = 12 page + 28 shell.

Detail (phase 3): 40 interactive nodes: 12 page nodes (as ADM-02, all matched) and 28 shell nodes.

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/OTH-02.png` | fake customer, Details tab |

## Observations

- Reached from ADM-01 rows; template leftover (finding, with ADM-01). No requirement derived.
