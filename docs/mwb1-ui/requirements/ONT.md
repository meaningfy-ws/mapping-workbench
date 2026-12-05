# Requirements: ONT

Derived from what ONT-01 … ONT-12 do as built (code at `6cb1672c`). Each requirement cites the
elements and code it comes from. Where the build falls short of the requirement, the gap is noted
and reported as a finding.

## Ontology files

| id | requirement | trace |
|---|---|---|
| REQ-ONT-001 | The system shall keep, per project, a set of ontology files in Turtle, identified by file name; a name may occur once per project. | ONT-01 list; `ontology_suite/models/ontology_file_resource.py:13-43`, `ontology_suite/adapters/ontology_file_beanie_repository.py:41-50` |
| REQ-ONT-002 | A user shall add one or more `.ttl` files to the project by picking or dropping them. | ONT-01.E05, E16, E17; `files-form/file-uploader.js:45`; `POST /ontology/ontology_files` (`ontology_suite/entrypoints/api/routes.py:86`) |
| REQ-ONT-003 | The system shall reject a file whose content is not valid Turtle, with a message naming the file and the error, before storing it. *Gap: only the extension, name length and non-empty content are checked; errors are not shown (FIND-028 and report).* | ONT-01.E17; `ontology_file_resource.py:32-43`; `file-resources/index.js:30-37` |
| REQ-ONT-004 | A user shall read the content of a stored file. | ONT-01.E10, E20; `GET /ontology/ontology_files/{name}`; `pages/app/ontology-files/index.js:69` |
| REQ-ONT-005 | A user shall find files by name (the build also matches content). | ONT-01.E06; `index.js:40` |
| REQ-ONT-006 | A user shall remove a file from the project, after confirming. *Gap: no confirmation.* | ONT-01.E12; `files-form/item-list-card.js:21` |
| REQ-ONT-007 | Files shall be read-only once stored: changing a file means removing it and adding the new version. | `mapping_workbench/backend/ontology_suite/adapters/ontology_file_beanie_repository.py:65` (update not implemented); no edit element |
| REQ-ONT-008 | Adding files shall bring the project's terms and namespaces up to date (the build starts discovery after every upload). *Gap: starts even when the upload failed, without telling the user; removing a file does not remove its terms.* | ONT-01.E17; `pages/app/ontology-files/index.js:64-67`; `ontology/services/terms.py:105-125` |

## Terms

| id | requirement | trace |
|---|---|---|
| REQ-ONT-010 | The system shall derive the project's terms from all its ontology files: classes (`rdfs:Class`, `owl:Class`), properties (`rdf:Property`, `owl:ObjectProperty`, `owl:DatatypeProperty`) and datatypes (`sh:datatype` of property shapes), each stored with its IRI, its prefixed short form and its type. | ONT-02.E08; `ontology/services/terms.py:27-72`, `:134-176` |
| REQ-ONT-011 | A user shall start term discovery on demand for the session project; it runs as a background task visible in the task list. | ONT-02.E08; `POST /ontology/tasks/discover_terms` (`ontology/entrypoints/api/routes.py:297-314`) |
| REQ-ONT-012 | A user shall browse the project's terms, search them by short form or IRI, filter by type, sort by term or type and page through them. | ONT-02.E05–E13; `pages/app/ontology-terms/index.js:37`, `sections/app/ontology-term/list-table.js:72-74` |
| REQ-ONT-013 | A user shall see a term's full IRI next to its short form. | ONT-02.E11 |
| REQ-ONT-014 | A user shall add, edit and delete a term by hand (IRI required; type CLASS or PROPERTY). *Gap: the screens exist (ONT-03, ONT-04, ONT-05) but are not linked; the view shows empty fields; the backend's DATA_TYPE type is not offered.* | ONT-03.E02–E04, ONT-04.E02–E04, ONT-05.E03–E04; `routes.py:239-285`; `ontology/models/term.py:14-17` |
| REQ-ONT-015 | Term lookups used by CM rule editing (search, prefixed list) shall return the session project's terms only. *Gap: `search_terms` and `prefixed_terms` read the terms of all projects.* | CM-03 autocomplete; `ontology/services/terms.py:228-240`, `:271-277` |

## Namespaces

| id | requirement | trace |
|---|---|---|
| REQ-ONT-020 | The system shall keep, per project, a table of prefix → namespace IRI, filled by discovery from: built-in defaults, custom namespaces, then the prefixes declared in the ontology files. | ONT-06 left table; `ontology/services/terms.py:145-154`; `ontology/resources/default_namespaces.json` |
| REQ-ONT-021 | A user shall browse, search, sort and page the project's namespaces and open one. | ONT-06.E05–E10, ONT-09 |
| REQ-ONT-022 | A user shall add, edit and delete a project namespace (prefix required, IRI optional). Deleting from the list shall ask for confirmation. *Gaps: no link to create (ONT-07); delete from the view (ONT-09.E05) does not confirm; the list keeps the deleted row.* | ONT-07, ONT-08, ONT-06.E11–E12, ONT-09.E04–E05; `routes.py:74-134` |
| REQ-ONT-023 | A user shall mark a namespace as not syncable, so that discovery does not overwrite its IRI. *Gap: on create the switch starts off though the intended default is on.* | ONT-07.E04, ONT-08.E04; `ontology/services/namespaces.py:41-62`; `sections/app/ontology-namespace/edit-form.js:33` |
| REQ-ONT-024 | The system shall give each namespace IRI one prefix for shortening terms, deterministically (the build picks one when several prefixes share an IRI). | `mapping_workbench/backend/ontology/services/namespaces.py:101-114` (e.g. `cv`/`cpov`/`cccev` → `cccev`) |
| REQ-ONT-025 | The project's namespaces shall define every prefix used by its CM rules; the user shall be told when a rule uses a prefix the project does not define. *Gap: the ePO namespace is `epo-not` (defaults) while CM rules use `epo`; nothing flags it on the namespaces screens.* | ONT-06; `default_namespaces.json:14`; report finding on `epo` |

## Custom namespaces

| id | requirement | trace |
|---|---|---|
| REQ-ONT-030 | A user shall keep a list of custom namespaces (prefix and an http(s) IRI, both required) that discovery adds to every project. The screen shall say that they apply to all projects. *Gap: scope not shown; the form marks the IRI optional while the backend requires it.* | ONT-10, ONT-11; `ontology/models/namespace.py:61-93`; `ontology/services/namespaces.py:79-80` |
| REQ-ONT-031 | A user shall add, edit and delete custom namespaces, deletion after confirmation. *Gap: edit (ONT-12) is not reachable; after create the user lands on the terms list.* | ONT-10.E02, E04–E05, ONT-11.E04, ONT-12.E04; `routes.py:137-211` |

## Use of terms and namespaces elsewhere

| id | requirement | trace |
|---|---|---|
| REQ-ONT-040 | When a CM rule is created or updated, the system shall check each `prefix:local` token of its target class path and target property path: the prefix must be in the project namespaces (else a prefix.cc lookup is tried) and the expanded IRI must be a project term; the rule records per-token validity and an overall VALID/INVALID. | CM-02, CM-03; `conceptual_mapping_rule/services/api.py:54`, `:83`, `:121-141`; `ontology/services/terms.py:191-213`; `ontology/adapters/namespace_handler.py:45-57`, `:88-112` |
| REQ-ONT-041 | A user shall re-run that check for all CM rules of the project (Terms Validator task). | TSK-03; `tasks/services/tasks.py:12-18` |
| REQ-ONT-042 | SPARQL assertions generated from CM rules shall declare each used prefix with its project namespace IRI; an undefined prefix shall be reported, not hidden (the build writes `PREFIX p: <^>` to make the query fail). | CM-08 / TSK-02; `package_validator/services/sparql_cm_assertions.py:44-53`, `:177` |
| REQ-ONT-043 | SHACL shapes generated from CM rules shall use the project namespaces as prefixes. | `mapping_workbench/backend/conceptual_mapping_rule/services/cm2shacl.py:49` |

Not required by the build (noted, not derived): downloading a file; showing which file a term comes
from; showing where a term or prefix is used (CM rules, SPARQL); versioning ontology files.
