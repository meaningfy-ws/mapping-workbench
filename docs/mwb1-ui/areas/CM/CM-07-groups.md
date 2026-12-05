# CM-07 Conceptual mapping groups

| | |
|---|---|
| Route | `/app/conceptual-mapping-rules/groups` |
| Reached from | nowhere in the UI: `paths.app.conceptual_mapping_rules.groups` (`paths.js:132`) is not used by any link, menu or tab; direct URL only |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/conceptual-mapping-rules/groups/index.js:134@6cb1672c`, table `sections/app/detailed-view-cm/list-table.js:13@6cb1672c`, search `sections/app/detailed-view-cm/list-search.js:27@6cb1672c`, API `api/detailed-view-cm/index.js:6@6cb1672c`; backend `conceptual_mapping_group/entrypoints/api/routes.py:22@6cb1672c`, model `conceptual_mapping_group/models/conceptual_mapping_group.py:15@6cb1672c` |
| Images | `img/CM-07.png`, `img/CM-07-search.png` |
| Capture | `captures/CM-07.json` |

![CM-07](../../img/CM-07.png)

## Purpose

Meant to list the "conceptual mapping groups" derived from the rules: for each rule a group name
`MG-<class>-<property>-…` computed from its class and property paths, the instance type (ontology
class), iterator XPath and SDK range (`ConceptualMappingGroup.group_name`,
`conceptual_mapping_group.py:33`). As built the page is an unreachable, empty prototype (FIND-125):

- groups are no longer created — rule creation has the call commented out with
  "FIXME: We dont create cm group for the moment because we dont use them now + bug"
  (`conceptual_mapping_rule/services/api.py:66@6cb1672c`); the collection `conceptual_mapping_groups`
  is empty (0 documents) and `GET /conceptual_mapping_group` returns `{"items": []}`;
- the 267 **mapping groups** the import did create (collection `mapping_groups`, linked from every
  rule) are a different entity and are not shown here or anywhere else in the CM area;
- `getList()` returns two hard-coded fake fragments (`epo:AwardCriterion`, `epo:Notice`,
  `api/detailed-view-cm/index.js:19`) used only to trigger the load; the selector that would show
  them is commented out (`groups/index.js:192`).

## Regions

1. Title "Groups Conceptual Mappings Rules", breadcrumb App › Groups Conceptual Mappings Rules.
2. Card: search box ("Search by project title"), filter chips line ("No filters applied"), table
   with 5 sortable columns, pagination.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| CM-07.E01 | breadcrumb | link | App | navigate | — | HOME-01 |
| CM-07.E02 | card | text input | Search by project title | on Enter adds a chip `Q:<text>` and filters title/description client-side (groups have neither) | — | `img/CM-07-search.png` |
| CM-07.E03 | card | chip with × | Q:… | removes the search | — | — |
| CM-07.E04 | header | sort header | INSTANCE_TYPE | client-side sort by `instance_type` | — | — |
| CM-07.E05 | header | sort header | ITERATOR_XPATH | sort | — | — |
| CM-07.E06 | header | sort header | GROUP_NAME | sort | — | — |
| CM-07.E07 | header | sort header | MIN_XSD_VERSION | sort by `min_sdk_version` | — | — |
| CM-07.E08 | header | sort header | MAX_XSD_VERSION | sort by `max_sdk_version` | — | — |
| CM-07.E09 | pagination | select | rows per page (25) | client-side | — | — |
| CM-07.E10 | pagination | buttons | first, previous, next, last | disabled (no rows) | — | — |

API calls on load: `GET /conceptual_mapping_group?project_id=…&page=0&limit=25`
(API-CONCEPTUAL-MAPPING-GROUP-01) → 200 `{"items": []}`; shell calls.

Check: 41 interactive nodes = 13 page + 28 shell.

Detail (phase 3): 41 interactive nodes: 13 page nodes, all matched (E01, E02, the table scroll region,
E04–E08, E09, 4 × E10) and 28 shell nodes.

## States

| State | Image | Notes |
|---|---|---|
| default (empty) | `img/CM-07.png` | no rows, no empty-state text. |
| search chip | `img/CM-07-search.png` | chip "Q:MG-:". |

## Observations

- Headers and cells are in different orders: header INSTANCE_TYPE, ITERATOR_XPATH, GROUP_NAME;
  cells group_name, iterator_xpath, instance_type (`detailed-view-cm/list-table.js:53–86`). Headers
  show raw field names in capitals.
- The search placeholder speaks of "project title" and searches `title`/`description`, fields a
  group does not have.
- "Conceptual Mappings Rules" (double plural) in the title; no CM tabs, no stepper highlight issue
  (the stepper highlights Conceptual Mappings).
