# HOME-01 Home: mapping process overview

| | |
|---|---|
| Route | `/` and `/app` (same component) |
| Reached from | the app logo / default landing after login; SHELL breadcrumb "Mapping Process" (to confirm in SHELL) |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/index.js:1@6cb1672c`, `mapping_workbench/frontend/src/pages/app/index.js:1@6cb1672c`, content `mapping_workbench/frontend/src/sections/home/home-app.js:13@6cb1672c` |
| Images | [`img/HOME-01.png`](../../img/HOME-01.png) (1600 px wide, full page) |
| Capture | [`captures/HOME-01.json`](../../captures/HOME-01.json) |

![HOME-01](../../img/HOME-01.png)

## Purpose

Landing page. It explains what Mapping Workbench is for (mapping XML schemas to OWL ontologies),
shows the mapping lifecycle as a diagram, and walks the user through 15 steps, each with a link to
the page where the step is done. It is a static guide: it holds no data and shows nothing about the
selected project's progress.

## Regions

1. **Shell** (shared, documented in SHELL): top bar (menu toggle, "Mapping Process" title, time
   zone, language, account), process stepper (6 stages), help-desk widget, settings button.
2. **Title and welcome**: "Mapping Workbench", one paragraph on the purpose of the platform.
3. **Figure 1. MWB Mapping workflow**: the lifecycle diagram (static image
   `mapping_workbench/frontend/public/mwb-schema.png`, 1080×273, not clickable).
4. **Step guide**: six sections, 15 numbered steps, each with one or two inline links.

## The process as the page describes it

### Figure 1 (diagram)

Six stages left to right, with one feedback arrow from *Validate Mapping Suite* back to *Define
Fields & Nodes*:

```mermaid
flowchart LR
  S((Setup Project)) --> F[Define Fields & Nodes] --> C[Define Conceptual Mapping Rules]
  C --> T[Define Technical Mapping] --> V[Validate Mapping Suite] --> E((Export Mapping Suite))
  V -- iterate --> F
```

The loop says that validation results send the user back to the source definition, and from there
forward through CM and TM again; there is no shorter loop drawn (for example from validation back to
the technical mapping only).

### The 15 steps

| Section | Step | Text (short) | Link label → route | Element |
|---|---|---|---|---|
| Setup Project | 1 | Set up your project; it binds the mapping scope | "creating a project" → `/app/projects/create` | E01 |
| | 2 | Organise test data (XML files) as Test Data Suites | "Add" → `/app/ontology-files` ⚠ | E02 |
| | 3 | Add ontology files | "Upload" → `/app/ontology-files` | E03 |
| | 4 | Browse ontology terms and namespaces; register extra namespaces | "Use" → `/app/ontology-terms` | E04 |
| Define XML Fields & Nodes | 5 | Define fields (leaf XPaths) and nodes (non-leaf XPaths) | "Specify" → `/app/fields-and-nodes/develop` | E05 |
| | 6 | Revise fields and nodes | "Overview" → `/app/fields-and-nodes/overview`; "Tree View" → `/app/fields-and-nodes/tree-view` | E06, E07 |
| Define Conceptual Mappings (CM) | 7 | Create CM rules: field/node → ontology concept, within an ontology fragment | "Create" → `/app/conceptual-mapping-rules/develop` | E08 |
| | 8 | Revise CMs | "Overview" → `/app/conceptual-mapping-rules/overview`; "Review" → `/app/conceptual-mapping-rules/review` | E09, E10 |
| Implement Technical Mappings (TM) | 9 | Implement RML rules from the CMs; run them on a sample file | "Implement" → `/app/triple-map-fragments` | E11 |
| | 10 | Add value-mapping resources (CSV, JSON, XML) | "Add" → `/app/value-mapping-resources` | E12 |
| Validate Mapping Rules (by Mapping Package) | 11 | Generate SPARQL ASK unit tests from CM rules; add SHACL shapes and custom SPARQL | "Generate" → `/app/sparql-test-suites` ⚠; "Add SHACL shapes" → `/app/shacl-test-suites`; "SPARQL ASK assertions" → `/app/sparql-test-suites` | E13, E14, E15 |
| | 12 | Organise resources and rules in mapping packages (or a "Default" package) | "Organise" → `/app/mapping-packages` | E16 |
| | 13 | Process a package: transform the selected sample data and validate, producing SPARQL and SHACL reports | "Process" → `/app/mapping-packages` | E17 |
| | 14 | Review the validation reports | "Review" → `/app/value-mapping-resources` ⚠ | E18 |
| Deploy Mapping Package | 15 | Export the package for production or sharing | "Export" → `/app/mapping-packages` | E19 |

⚠ = the link does not lead where the step says (see Observations).

### Three names for the same lifecycle

The page, the diagram and the shell stepper each name the stages differently:

| Diagram (Figure 1) | Guide section | Shell stepper (top) → route |
|---|---|---|
| Setup Project | Setup Project (steps 1–4) | Source & Target → `/app/test-data-suites` |
| Define Fields & Nodes | Define XML Fields & Nodes (5–6) | Elements Definition → `/app/fields-and-nodes/overview` |
| Define Conceptual Mapping Rules | Define Conceptual Mappings (7–8) | Conceptual Mappings → `/app/conceptual-mapping-rules/overview` |
| Define Technical Mapping | Implement Technical Mappings (9–10) | Technical Mappings → `/app/triple-map-fragments` |
| Validate Mapping Suite | Validate Mapping Rules (by Mapping Package) (11–14) | Quality Control → `/app/sparql-test-suites` |
| Export Mapping Suite | Deploy Mapping Package (15) | Mapping Packages → `/app/mapping-packages` |

The stages line up one to one, but the vocabulary drifts: *Mapping Suite* (diagram) vs *Mapping
Package* (guide, stepper); *Fields & Nodes* (diagram, guide) vs *Elements* (stepper); *Setup
Project* vs *Source & Target*; *Validate* vs *Quality Control*. The stepper's last stage is the
package list, where processing and export both happen, so it merges the diagram's last two stages
(validate and export) on one page.

## Active elements

Page elements only; shell elements are in SHELL.

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| HOME-01.E01 | Step 1 | link | creating a project | navigate | — | `/app/projects/create` (`home-app.js:17`) |
| HOME-01.E02 | Step 2 | link | Add | navigate | — | `/app/ontology-files` (`home-app.js:18`) — FIND-001 |
| HOME-01.E03 | Step 3 | link | Upload | navigate | — | `/app/ontology-files` (`home-app.js:19`) |
| HOME-01.E04 | Step 4 | link | Use | navigate | — | `/app/ontology-terms` (`home-app.js:20`) |
| HOME-01.E05 | Step 5 | link | Specify | navigate | — | `/app/fields-and-nodes/develop` (`home-app.js:21`) |
| HOME-01.E06 | Step 6 | link | Overview | navigate | — | `/app/fields-and-nodes/overview` (`home-app.js:22`) |
| HOME-01.E07 | Step 6 | link | Tree View | navigate | — | `/app/fields-and-nodes/tree-view` (`home-app.js:23`) |
| HOME-01.E08 | Step 7 | link | Create | navigate | — | `/app/conceptual-mapping-rules/develop` (`home-app.js:24`) |
| HOME-01.E09 | Step 8 | link | Overview | navigate | — | `/app/conceptual-mapping-rules/overview` (`home-app.js:25`) |
| HOME-01.E10 | Step 8 | link | Review | navigate | — | `/app/conceptual-mapping-rules/review` (`home-app.js:26`) |
| HOME-01.E11 | Step 9 | link | Implement | navigate | — | `/app/triple-map-fragments` (`home-app.js:27`) |
| HOME-01.E12 | Step 10 | link | Add | navigate | — | `/app/value-mapping-resources` (`home-app.js:28`) |
| HOME-01.E13 | Step 11 | link | Generate | navigate | — | `/app/sparql-test-suites` (`home-app.js:29`) — FIND-002 |
| HOME-01.E14 | Step 11 | link | Add SHACL shapes | navigate | — | `/app/shacl-test-suites` (`home-app.js:30`) |
| HOME-01.E15 | Step 11 | link | SPARQL ASK assertions | navigate | — | `/app/sparql-test-suites` (`home-app.js:31`) |
| HOME-01.E16 | Step 12 | link | Organise | navigate | — | `/app/mapping-packages` (`home-app.js:32`) |
| HOME-01.E17 | Step 13 | link | Process | navigate | — | `/app/mapping-packages` (`home-app.js:33`) |
| HOME-01.E18 | Step 14 | link | Review | navigate | — | `/app/value-mapping-resources` (`home-app.js:34`) — FIND-003 |
| HOME-01.E19 | Step 15 | link | Export | navigate | — | `/app/mapping-packages` (`home-app.js:35`) |

Non-interactive: title, welcome text, Figure 1 image (`home-app.js:70`), section headings.

Check: 47 interactive nodes = 19 page + 28 shell.

Detail (phase 3): the capture at 1600 px lists 47 interactive nodes: 19 page links (E01–E19, all
matched) and 28 shell nodes documented in [SHELL-01](../SHELL/SHELL-01-app-shell.md).

## States

| State | Image | Notes |
|---|---|---|
| default | `img/HOME-01.png` | The only state: the page has no data, no dialogs, no empty or error state. |

API calls on load (all from the shell, none from the page): `GET /users/me`, `GET /app/settings`,
`GET /projects?page=0`, all 200.

## Observations

- The guide is static: it does not show which steps the selected project has done, and it is the
  same for every project and every user.
- Several steps link to a list page rather than to the action named: "Generate" (step 11) opens the
  SPARQL test suite list, not a generation action; "Organise", "Process" and "Export" (steps 12, 13,
  15) all open the same package list.
- Step 2 and step 14 link to the wrong page (FIND-001, FIND-003).
- The duplicate link labels ("Add", "Overview", "Review" twice each) are used as React keys
  (`home-app.js:38`), so React gets duplicate keys (FIND-004).
- "Step 3: Add a Ontology files" — grammar slip in the step title (cosmetic).
