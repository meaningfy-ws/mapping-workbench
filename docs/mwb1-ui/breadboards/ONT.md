# Breadboard: ONT

Places are screens (ids from [index.md](../index.md)); affordances in `[brackets]`; `→` is a
connection; `⇢` is a background effect (a task or data another area reads). Places outside the area
are named by id or route.

## Entry points

- SHELL stepper "Source & Target" → `/app/test-data-suites` (TDS-01) [Ontology Files tab] → ONT-01
- HOME-01 [Add] (step 2), [Upload] (step 3) → ONT-01; HOME-01 [Use] (step 4) → ONT-02
- No menu entry, link or button reaches ONT-03, ONT-05, ONT-07, ONT-10 (as a route) or ONT-12.

## Source & Target tabs (on ONT-01, ONT-02, ONT-06)

- [Source Files] → TDS-01 · [Ontology Files] → ONT-01 · [Ontology Terms] → ONT-02 · [Namespaces] → ONT-06

## ONT-01 Ontology files

- ONT-01 [Search] [grid | list] → ONT-01 (filtered / other layout)
- ONT-01 [file name / icon] → ONT-01/view (dialog: read-only Turtle) → [Esc / backdrop] → ONT-01
- ONT-01 [⋮] → ONT-01/card-menu
  - [Copy Link] → ONT-01 (does nothing)
  - [Delete] → ONT-01 (file gone at once; its terms and namespaces stay)
- ONT-01 [Add ontology file] → ONT-01/upload (dialog)
  - [Format: TTL] (disabled) [dropzone .ttl] → [Upload] → ONT-01 ⇢ Terms Discovery Task (always,
    even if the upload failed) ⇢ ONT-02 terms, ONT-06 namespaces
  - [×] → ONT-01

## ONT-02 Ontology terms

- ONT-02 [Search Terms] [Filter: All / CLASS / PROPERTY] [TERM ↕] [TYPE ↕] [pagination] → ONT-02
- ONT-02 [›] → ONT-02 (row expanded: full IRI)
- ONT-02 [Discover Terms] → ONT-02 (reload) ⇢ Terms Discovery Task (no confirmation) ⇢ ONT-02,
  ONT-06; ⇢ TSK-01 (task list)
- (no row action) — ONT-03, ONT-04, ONT-05 are not reachable from here

## ONT-03 / ONT-04 / ONT-05 Term create, edit, view

- ONT-03 [← Ontology Terms] [Cancel] → ONT-02 · [Create] → ONT-03 (stays, toast)
- ONT-05 [← Ontology Terms] → ONT-02 · [Edit] → ONT-04 · [Delete] → ONT-02 (no confirmation)
- ONT-04 [← Ontology Terms] [Cancel] → ONT-02 · [Update] → ONT-04 (stays, toast)

## ONT-06 Namespaces (with ONT-10 embedded on the right)

- ONT-06 [Search] [PREFIX ↕] [URI ↕] [pagination] → ONT-06
- ONT-06 [… row menu] → [View] → ONT-09 · [Edit] → ONT-08 · [Delete] → ONT-06/delete-confirm →
  [Yes] → ONT-06 (row still shown until reload) / [No] → ONT-06
- ONT-06 right: [Search] [Add] → ONT-11 · [… row menu] → [Delete] → confirm → ONT-06
- (no Add for project namespaces) — ONT-07 is not reachable

## ONT-07 / ONT-08 / ONT-09 Namespace create, edit, view

- ONT-07 [← Ontology Namespaces] [Cancel] → ONT-06 · [Create] → ONT-06
- ONT-08 [← Ontology Namespaces] [Cancel] → ONT-06 · [Update] → ONT-08 (stays)
- ONT-09 [← Ontology Namespaces] → ONT-06 · [Edit] → ONT-08 · [Delete] → ONT-06 (no confirmation)

## ONT-10 / ONT-11 / ONT-12 Custom namespaces

- ONT-10 [Add] → ONT-11 · [… row menu] → [Delete] → confirm → ONT-10
- ONT-11 [← Ontology Namespaces] → ONT-06 · [Cancel] → ONT-10 · [Create] → **ONT-02** ⇢ (at the
  next discovery of every project) project namespaces ONT-06
- ONT-12 [← Custom Namespaces] [Cancel] → ONT-10 · [Update] → ONT-12 (stays)

## Connections leaving the area (data, not links)

- ONT-02 terms + ONT-06 namespaces ⇢ CM rule create/update (CM-02, CM-03): target class path and
  target property path are split into `prefix:local` tokens, each expanded with the project
  namespaces and looked up in the terms; the rule gets `terms_validity` VALID/INVALID
  (`conceptual_mapping_rule/services/api.py:121-141`, `ontology/services/terms.py:191-213`).
- TSK-03 [Run] (Terms Validator, `/app/tasks/terms_validator`) ⇢ the same check for every CM rule
  of the project (`tasks/services/tasks.py:12-18`); no confirmation (not run).
- CM-01 list ⇢ shows the validity per rule (`sections/app/conceptual-mapping-rule/list-table.js:682-697`).
- CM-03 edit form ⇢ term autocomplete from `GET /ontology/prefixed_terms`
  (`sections/app/conceptual-mapping-rule/edit-form.js:127`) and `GET /ontology/search_terms`.
- ONT-06 namespaces ⇢ CM-08 / TSK-02 generate CM assertions: each prefix used in a rule becomes a
  `PREFIX p: <iri>` line; an unknown prefix becomes `PREFIX p: <^>`, an invalid query on purpose
  (`package_validator/services/sparql_cm_assertions.py:44-53`, `:177`).
- ONT-06 namespaces ⇢ SHACL shape generation from CM rules (`conceptual_mapping_rule/services/cm2shacl.py:49`).
- ONT-01 files ⇢ terms discovery (all files parsed into one graph: one invalid file stops it, FIND-028).
- PRJ-02 project create with "automatically discover namespaces" ⇢ starts terms discovery too, but
  for the **session** project, not the new one (`sections/app/project/edit-form.js:88-93`, `:191-192`;
  `api/ontology-terms/index.js:34-38` reads the session project).
