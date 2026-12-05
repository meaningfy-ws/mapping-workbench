# PKG-04 Mapping package: view

| | |
|---|---|
| Route | `/app/mapping-packages/[id]/view` (`id` = package) |
| Reached from | PKG-01.E16; PKG-07.E02 (breadcrumb "States"); PKG-04.E09 is the only list of states (PKG-06 crashes) |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/mapping-packages/[id]/view.js:40@6cb1672c`; tabs: details `mapping_workbench/frontend/src/sections/app/mapping-package/details.js:15@6cb1672c`, assets `mapping_workbench/frontend/src/sections/app/mapping-package/resources.js:10@6cb1672c` (rows `mapping_workbench/frontend/src/sections/app/file-manager/file-resource-collections-list.js:71@6cb1672c`), rules `mapping_workbench/frontend/src/sections/app/mapping-package/mapping-package-rules-view.js:1@6cb1672c` (table of CM-01), triple maps `mapping_workbench/frontend/src/sections/app/mapping-package/triple-mapping.js:15@6cb1672c`, states `mapping_workbench/frontend/src/sections/app/mapping-package/state/states_view.js:43@6cb1672c` (table `state/list-table.js:26`) |
| Images | `img/PKG-04.png` (Details) and the tab images below |
| Capture | `captures/PKG-04.json`, `-assets`, `-mapping-rules`, `-triple-maps`, `-states-run4`, `-states` |

![PKG-04](../../img/PKG-04.png)

## Purpose

One package in full: its metadata, the assets it validates, the CM rules and RML triple map
fragments that belong to it, and the list of its saved **states** (each processing run that finished
saves one), from which the reports (PKG-07) are opened.

## Regions

1. **Back link** "Mapping Packages"; **header**: title (h5), id chip.
2. **Tabs** (local state, not in the URL): Details, Assets, Mapping Rules, Triple Map Fragments, States.
3. **Tab content**, one of the five panels below.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| PKG-04.E01 | header | link | ← Mapping Packages | navigate | — | PKG-01 |
| PKG-04.E02 | tabs | tab | Details | read-only list: Description, Identifier, Mapping Version, EPO Version, eForms Subtype, Start Date, End Date, eForms SDK version | GET `/mapping_packages/{id}` (API-MAPPING-PACKAGES-05) on load | `img/PKG-04.png` |
| PKG-04.E03 | tabs | tab | Assets | four cards (Test Data Suites, SHACL Test Suites, SPARQL Test Suites, Value Mapping Resources) listing the linked collections | GET `/test_data_suites?ids=…`, `/shacl_test_suites?ids=…`, `/sparql_test_suites?ids=…`, `/resource_collections?ids=…` | `img/PKG-04-assets.png` |
| PKG-04.E04 | Assets | link (card title) | Test Data Suites / SHACL Test Suites / SPARQL Test Suites / Value Mapping Resources | navigate to the collection list | — | TDS-01, SHC-01, SPQ-01, VMR-01 |
| PKG-04.E05 | Assets, row | text button | Assets | opens the collection's resource manager | — | TDS-05, SHC-05, SPQ-05, VMR-05 |
| PKG-04.E06 | Assets, row | text button | Edit | opens the collection's edit page | — | TDS-03, SHC-03, SPQ-03, VMR-03 |
| PKG-04.E07 | tabs | tab | Mapping Rules | the CM rule table of CM-01, filtered to this package: search, Filter (Terms), Detailed View, sort, row expand, cell editors, row menu, pagination — same elements and behaviour as CM-01.E04–E08 and E12–E40 (no CM tabs, no Generate/Add buttons) | GET `/conceptual_mapping_rules?mapping_packages={id}&project=…&page=0`, `/generic_triple_map_fragments`, `/mapping_packages`, `/sparql_test_suites/project/file_resources?type=cm_assertion` | `img/PKG-04-mapping-rules.png`; row actions lead to CM-03, CM-04 |
| PKG-04.E08 | tabs | tab | Triple Map Fragments | card "RML Triple Maps": a multi-select of all generic triple map fragments (by file name), pre-filled with those linked to the package | GET `/generic_triple_map_fragments?mapping_package_id={id}…`, GET `/generic_triple_map_fragments?project=…` | `img/PKG-04-triple-maps.png` |
| PKG-04.E09 | Triple Map Fragments | multi-select (chips) | Triple Map Fragments | choose fragments; chips can be removed by deselecting in the menu | — | — |
| PKG-04.E10 | Triple Map Fragments | button | Update | sets the package's fragment list; toast "Triple Map Fragments Updated" (not pressed on imported data) | `/generic_triple_map_fragments/update_mapping_package` `{mapping_package_id, triple_map_fragments}` (`api/triple-map-fragments/generic.js:29`) | — |
| PKG-04.E11 | tabs | tab | States | search + state table | GET `/mapping_packages/{id}/states?page=0` (API-MAPPING-PACKAGES-07) | `img/PKG-04-states-run4.png` |
| PKG-04.E12 | States | text input + icon button | Search | client-side search on title and description; applied on Enter | — | — |
| PKG-04.E13 | States, header | sort header | Title / Description / Version / Created | client-side sort | — | — |
| PKG-04.E14 | States, row | icon button (…) "Actions" | — | row menu: View, Delete, Export | — | — |
| PKG-04.E15 | States, row menu | menu item | View | navigate | GET (on PKG-07) | PKG-07 |
| PKG-04.E16 | States, row menu | menu item | Delete | confirmation "Delete It?" then deletes the state gate and its GridFS content, and the browser cache entry | DELETE `/mapping_packages/state/{sid}` (API-MAPPING-PACKAGES-09) | — (not pressed: real states) |
| PKG-04.E17 | States, row menu | menu item | Export ("Exporting..." while busy) | downloads `<identifier>_<state id>.zip` | GET `/package_exporter/export_specific_package_state?project_id&package_id&state_id` (API-PACKAGE-EXPORTER-02) | file download |
| PKG-04.E18 | States | select + buttons | rows per page, pages | client-side paging | — | — |
| PKG-04.E19 | States | info box | No Data ! | shown when the package has no state | — | — |

Check: 34 interactive nodes = 6 page + 28 shell.

Detail (phase 3): the Details tab has 6 page nodes, all matched (E01, and the tab strip E02, E03,
E07, E08, E11). The other tabs are counted in their captures (assets 56, mapping rules 120, triple
maps 37, states 48 nodes).

## States

| State | Image | Notes |
|---|---|---|
| Details | `img/PKG-04.png` | the eForms package: version 1.1.0, ePO 4.0.0, 46 subtypes, SDK 1.13, no dates |
| Assets | `img/PKG-04-assets.png` | 6 test data suites, SHACL suite `epo`, SPARQL suite `cm_assertions`, value mapping resources `Default` |
| Mapping Rules | `img/PKG-04-mapping-rules.png` | 1226 rules, 25 per page |
| Triple Map Fragments | `img/PKG-04-triple-maps.png` | 86 fragments linked |
| States, run 4 in progress | `img/PKG-04-states-run4.png` | one state (run 3, 16:15:58); the running run 4 does not appear (nothing until it saves) |
| States, after run 4 | `img/PKG-04-states.png` | two states, newest first (run 4 16:55:02, run 3 16:15:58); identical title, description and version, so only the Created time tells them apart |
| State row menu | `img/PKG-04-state-menu.png` | View / Delete / Export on the run 4 row (Delete not pressed) |

## Observations

- FIND-087 (SPARQL suite DBRef names the collection `shacl_test_suites`): **no visible effect**.
  The Assets tab (E03) filters by id only (`resources.js:35`), so the SPARQL card lists
  `cm_assertions` correctly, and processing used the suite (run 3's SPARQL report has 917 queries).
  The wrong collection name is only in the stored DBRef.
- A state row shows the package's title, description and mapping version, copied at run time: all
  states of a package look alike, told apart only by Created. No run status, no counts, no id.
- The tab is not in the URL: PKG-07's "States" link (PKG-07.E02) lands on Details, not here.
