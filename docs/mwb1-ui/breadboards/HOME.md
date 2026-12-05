# Breadboard: HOME

Places are screens (ids from [index.md](../index.md)); affordances in `[brackets]`; `→` is a
connection. Places not yet documented are named by route.

## HOME-01 Home

- HOME-01 [creating a project] → `/app/projects/create`
- HOME-01 [Add] (test data, step 2) → `/app/ontology-files` (FIND-001; intended: `/app/test-data-suites`)
- HOME-01 [Upload] → `/app/ontology-files`
- HOME-01 [Use] → `/app/ontology-terms`
- HOME-01 [Specify] → `/app/fields-and-nodes/develop`
- HOME-01 [Overview] (fields) → `/app/fields-and-nodes/overview`
- HOME-01 [Tree View] → `/app/fields-and-nodes/tree-view`
- HOME-01 [Create] → `/app/conceptual-mapping-rules/develop`
- HOME-01 [Overview] (CM) → `/app/conceptual-mapping-rules/overview`
- HOME-01 [Review] (CM) → `/app/conceptual-mapping-rules/review`
- HOME-01 [Implement] → `/app/triple-map-fragments`
- HOME-01 [Add] (value mappings) → `/app/value-mapping-resources`
- HOME-01 [Generate] → `/app/sparql-test-suites` (FIND-002)
- HOME-01 [Add SHACL shapes] → `/app/shacl-test-suites`
- HOME-01 [SPARQL ASK assertions] → `/app/sparql-test-suites`
- HOME-01 [Organise] / [Process] / [Export] → `/app/mapping-packages`
- HOME-01 [Review] (reports, step 14) → `/app/value-mapping-resources` (FIND-003; intended: package state reports)

Outgoing only: HOME-01 has no inbound connection from page content; it is reached through the shell.
