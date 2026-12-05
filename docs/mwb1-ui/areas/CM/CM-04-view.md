# CM-04 View conceptual mapping rule

| | |
|---|---|
| Route | `/app/conceptual-mapping-rules/[id]/view` (shown with rule 6 `6b140b8eeb687b428af7d9e9`) |
| Reached from | CM-01.E15 (click on the SDK element id in the "Conceptual Field/Group" column) |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/conceptual-mapping-rules/[id]/view.js:28@6cb1672c` |
| Images | `img/CM-04.png` |
| Capture | `captures/CM-04.json` |

![CM-04](../../img/CM-04.png)

## Purpose

Meant to show one rule read-only. As built it shows only the rule id: the heading reads
`item.title` (a CM rule has no title) and the only tab, "Details", renders an empty grid
(`view.js:128–141`). Half-built (FIND-121).

## Regions

1. Back link "Conceptual Mapping Rules".
2. Header: empty heading, id chip.
3. Tabs: "Details" (only tab), empty content.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| CM-04.E01 | back link | link | ← Conceptual Mapping Rules | navigate | — | CM-01 |
| CM-04.E02 | tabs | tab | Details | the only tab; selected; shows nothing | — | — |

API calls on load: `GET /conceptual_mapping_rules/{id}` (200) plus the shell calls. The rule is
loaded and then not displayed.

Check: 30 interactive nodes = 2 page + 28 shell.

Detail (phase 3): 30 interactive nodes: 2 page nodes (E01, E02), 28 shell nodes.

## States

| State | Image | Notes |
|---|---|---|
| default | `img/CM-04.png` | id chip only. |
| unknown id | — | not captured; the page returns nothing while `item` is empty (`view.js:48`). |

## Observations

- No Edit button: the only way on is the back link; the user has to go back to CM-01 and use the row
  menu to edit.
- Same hook-order defect as CM-03 (`view.js:30–42`, FIND-123); React logs the warning on load.
- The expanded row of CM-01 (E14) and the cards of CM-06 are the actual read views of a rule.
