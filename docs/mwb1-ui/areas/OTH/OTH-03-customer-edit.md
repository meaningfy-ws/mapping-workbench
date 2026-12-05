# OTH-03 Customer edit (template, fake data)

| | |
|---|---|
| Route | `/app/customers/[customerId]/edit` (id ignored) |
| Reached from | ADM-01.E09 and OTH-01 row pencils; ADM-02.E02 / OTH-02 "Edit" (literal `/app/customers/:customerId/edit`) |
| Roles | any logged-in, verified user |
| Source | `mapping_workbench/frontend/src/pages/app/customers/[customerId]/edit.js:1@6cb1672c` |
| Images | `img/OTH-03.png` |
| Capture | [`captures/OTH-03.json`](../../captures/OTH-03.json) |

![OTH-03](../../img/OTH-03.png)

## Works? What it shows

The template's "Edit Customer" form with the fake customer. Update shows "Customer updated" after
half a second and stores nothing. Same page as ADM-03.

## Active elements

| id | maps to | note |
|---|---|---|
| OTH-03.E01 | ADM-03.E01 | identical |
| OTH-03.E02 | ADM-03.E02 | identical |
| OTH-03.E03 | ADM-03.E03 | identical |
| OTH-03.E04a | ADM-03.E04a | identical |
| OTH-03.E04b | ADM-03.E04b | identical |
| OTH-03.E04c | ADM-03.E04c | identical |
| OTH-03.E04d | ADM-03.E04d | identical |
| OTH-03.E05 | ADM-03.E05 | identical |
| OTH-03.E06a | ADM-03.E06a | identical |
| OTH-03.E06b | ADM-03.E06b | identical |
| OTH-03.E07 | ADM-03.E07 | identical |
| OTH-03.E08 | ADM-03.E08 | identical, including the fake save |

Check: 40 interactive nodes = 12 page + 28 shell.

Detail (phase 3): 40 interactive nodes: 12 page nodes (as ADM-03, all matched) and 28 shell nodes.

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/OTH-03.png` | fake customer in the form |

## Observations

- Pretends to save (finding, with ADM-03). No requirement derived.
