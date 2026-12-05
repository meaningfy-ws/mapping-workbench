# Requirements: HOME

Derived from what HOME-01 does as built. Each requirement cites the elements and code it comes from.

| id | requirement | trace |
|---|---|---|
| REQ-HOME-001 | The application shall offer a landing page that states its purpose: collaborative mapping of XML schemas to OWL ontologies across the mapping lifecycle. | HOME-01 region 2; `home-app.js:58@6cb1672c` |
| REQ-HOME-002 | The landing page shall show the mapping lifecycle as six stages — set up project, define fields and nodes, define conceptual mapping rules, define technical mapping, validate, export — with validation feeding back into the definition of fields and nodes. | HOME-01 Figure 1; `home-app.js:70@6cb1672c` |
| REQ-HOME-003 | The landing page shall guide the user through the lifecycle as ordered steps, each step linking to the page where it is done. | HOME-01.E01–E19; `home-app.js:16@6cb1672c` |
| REQ-HOME-004 | The lifecycle shall be: set up a project; organise test data in test data suites; add ontology files; browse terms and namespaces and register extra namespaces; define fields (leaf XPaths) and nodes (non-leaf XPaths); define conceptual mapping rules from fields/nodes to ontology concepts within ontology fragments; implement them as RML rules, testable on a sample file; add value-mapping resources; create SPARQL ASK tests (generated from CM rules) and SHACL shapes; group resources and rules in mapping packages (a "Default" package for simple projects); process a package (transform sample data, validate, report); review the reports; export the package. | HOME-01 steps 1–15 |
| REQ-HOME-005 | Conceptual mapping rules shall serve as the specification for the technical mappings and as the source for generated tests. | HOME-01 CM section text; `home-app.js:149@6cb1672c` |

Not required by the page as built (noted, not derived): per-project progress on the landing page.
