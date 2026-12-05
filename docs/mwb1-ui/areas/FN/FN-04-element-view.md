# FN-04 View a structural element

| | |
|---|---|
| Route | `/app/fields-and-nodes/overview/[id]/view` |
| Reached from | FN-01.E17 (row menu View) |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/fields-and-nodes/overview/[id]/view.js:26@6cb1672c`, details `mapping_workbench/frontend/src/sections/app/fields-registry/basic-details.js:10@6cb1672c` |
| Images | `img/FN-04.png`, `img/FN-04-zz.png` |
| Capture | [`captures/FN-04.json`](../../captures/FN-04.json) |

![FN-04](../../img/FN-04.png)

## Purpose

Read everything the registry knows about one element, as imported from the SDK.

## Regions

Back link; header (name, then SDK id; only the SDK id when there is no name); tab "Details"; property
list: Element ID, Name, Parent ID, Absolute XPath, Relative XPath, Repeatable, Value Type, Legal Type,
Element Type, then unlabelled lists of versions and descriptions.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| FN-04.E01 | top | link | ← Fields Overview | navigate | — | FN-01 |
| FN-04.E02 | tabs | tab | Details | the only tab | — | — |

Load: `GET /fields_registry/elements/{id}` (`view.js:35`).

Check: 30 interactive nodes = 2 page + 28 shell.

Detail (phase 3): 30 interactive nodes: 2 page nodes (E01, E02) and 28 shell nodes (SHELL-01).

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/FN-04.png` | `BT-01(c)-Procedure` "Procedure Legal Basis (ID)": value type `id`, legal type `CODE`, element type field, version 1.13.3 |
| zz | `img/FN-04-zz.png` | the hand-made ZZ element: empty name, no versions |

## Observations

- Read only: no Edit or Delete button, and no link to the CM rules that use the element, to its
  parent node, or to its children.
- "Repeatable" shows nothing for both true and false: the boolean is passed as the display value
  (`basic-details.js:49`) (finding, cosmetic). The list on FN-01 shows "Yes"/"No" for the same data.
- Privacy and code-list data, shown in the FN-01 expanded row, are not shown here.
- React warns that a `<pre>` (syntax highlighter) is nested in a `<p>`.
