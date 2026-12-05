# Requirements: API

Derived from what the backend HTTP API offers as built (`6cb1672c`), read from the OpenAPI spec and
the route code. They state what a client can do, not how the UI uses it. Operation ids and details:
[`api/index.md`](../api/index.md). Handler paths are relative to `mapping_workbench/backend/` and
pinned to `@6cb1672c`; exact lines are in the per-tag pages.

## Platform

| id | requirement | trace |
|---|---|---|
| REQ-API-001 | The API shall be served under one root path, `/api/v1`, and publish its OpenAPI 3.1 description with Swagger UI and ReDoc. | API-01; `core/entrypoints/api/main.py:44`, `:46` |
| REQ-API-002 | Every operation except login, registration, password reset, e-mail verification and Google OAuth shall require an active, verified user, presented as a JWT bearer token. | API-AUTH-01…09 (public); all others; `core/entrypoints/api/main.py:82`, `security/services/user_manager.py:78` |
| REQ-API-003 | User administration, token tools, activity tracking, demo reset and validation comments shall require the admin role (superuser or role `ADMIN`). | API-USERS-01…09, API-SECURITY-01…02, API-TRACKING-01…02, API-DEMO-01, API-PACKAGE-VALIDATOR-12…15; `security/services/user_manager.py:82` |
| REQ-API-004 | A client shall be able to read the application version and name. | API-UNTAGGED-02, API-SETTINGS-01; `core/entrypoints/api/routes.py`, `config/entrypoints/api/routes.py` |
| REQ-API-005 | Long-running work (imports, transformations, package processing, generation, term discovery) shall run as server-side tasks; a client starts a task and gets a task record back instead of waiting for the result. | API-PACKAGE-PROCESSOR-01, API-PACKAGE-IMPORTER-03, API-TEST-DATA-SUITES-13/14/18, API-SPARQL-TEST-SUITES-07, API-SHACL-TEST-SUITES-07, API-FIELDS-REGISTRY-12, API-ONTOLOGY-17/22, API-CONCEPTUAL-MAPPING-RULES-07; `task_manager/services/task_wrapper.py` |
| REQ-API-006 | A client shall be able to list tasks with their status, cancel a task, delete one task and delete all tasks. | API-TASK-MANAGER-01…04; `task_manager/entrypoints/api/routes.py` |
| REQ-API-007 | List operations shall be paginated (`page`, `limit`) and filterable by project and free text (`q`), returning `items` and a total `count`. | e.g. API-PROJECTS-01, API-MAPPING-PACKAGES-01, API-TEST-DATA-SUITES-03; `*/models/entity_api_response.py` |

## Authentication and users

| id | requirement | trace |
|---|---|---|
| REQ-API-010 | A client shall be able to log in with e-mail and password to get a JWT, and log out. | API-AUTH-01, 02; `security/entrypoints/api/routes.py` (fastapi-users) |
| REQ-API-011 | A person shall be able to register, ask for and use a password-reset token, and ask for and use an e-mail verification token. | API-AUTH-03…07; `security/entrypoints/api/routes.py` |
| REQ-API-012 | A person shall be able to log in with Google (OAuth2 authorize and callback); accounts are linked by e-mail and start unverified. | API-AUTH-08, 09; `security/entrypoints/api/routes.py:35` |
| REQ-API-013 | A user shall be able to read and update their own profile, check whether they are verified, set the project of their session and save their app settings. | API-USERS-10…14; `user/entrypoints/api/routes.py` |
| REQ-API-014 | An admin shall be able to list users (filter by active), list the role values, change roles, and authorise, unauthorise, activate, deactivate, verify and unverify users in bulk. | API-USERS-01…09; `user/entrypoints/api/routes.py` |
| REQ-API-015 | A superuser shall be able to read, update and delete any user by id. | API-USERS-15…17; `user/entrypoints/api/routes.py:197` (fastapi-users) |
| REQ-API-016 | An admin shall be able to generate a JWT for any user name and decode any JWT. | API-SECURITY-01, 02; `security/entrypoints/api/routes.py` |
| REQ-API-017 | An admin shall be able to read the list of tracked users and their activities. | API-TRACKING-01, 02; `tracking/entrypoints/api/routes.py` |

## Projects and source data

| id | requirement | trace |
|---|---|---|
| REQ-API-020 | A client shall be able to create, list, read, update and delete projects. | API-PROJECTS-01…05; `project/entrypoints/api/routes.py` |
| REQ-API-021 | A client shall be able to clean up a project (remove orphan shared resources, as a task) and download its source files as an archive. | API-PROJECTS-06, 07; `project/entrypoints/api/routes.py` |
| REQ-API-022 | A client shall be able to manage test data suites and their files: CRUD on suites and files, read a file's content, assign suites to mapping packages, import suites from an archive (task), and list files as a tree. | API-TEST-DATA-SUITES-01…12, 15, 18; `test_data_suite/entrypoints/api/routes.py` |
| REQ-API-023 | A client shall be able to upload, list, read and delete XSD schema files of a project. | API-XSD-SCHEMA-01…04; `xsd_schema/entrypoints/api/routes.py` |
| REQ-API-024 | A client shall be able to upload, list, read and delete ontology files of a project. | API-ONTOLOGY-23…26; `ontology_suite/entrypoints/api/routes.py` |
| REQ-API-025 | A client shall be able to manage resource collections (value-mapping resources) and their files, and assign collections to mapping packages. | API-RESOURCE-COLLECTIONS-01…11; `resource_collection/entrypoints/api/routes.py` |

## Ontology

| id | requirement | trace |
|---|---|---|
| REQ-API-030 | A client shall be able to manage ontology namespaces (CRUD, bulk create) and custom namespaces (CRUD). | API-ONTOLOGY-01…11; `ontology/entrypoints/api/routes.py` |
| REQ-API-031 | A client shall be able to manage ontology terms (CRUD), discover terms from the project's ontology files (task), search terms, list prefixed terms and ask whether a term is known. | API-ONTOLOGY-12…17, 19…21; `ontology/entrypoints/api/routes.py` |
| REQ-API-032 | A client shall be able to check that the ontology terms used in a piece of content are valid, and run a terms validator over the project (task). | API-ONTOLOGY-18, 22; `ontology/entrypoints/api/routes.py` |

## Fields and nodes

| id | requirement | trace |
|---|---|---|
| REQ-API-040 | A client shall be able to manage structural elements (fields and nodes): CRUD, insert-or-update, read them as a tree and as labels. | API-FIELDS-REGISTRY-01…06, 14, 15; `fields_registry/entrypoints/api/routes.py` |
| REQ-API-041 | A client shall be able to read and delete versioned views of structural elements and search them by eForms SDK version. | API-FIELDS-REGISTRY-07…10; `fields_registry/entrypoints/api/routes.py` |
| REQ-API-042 | A client shall be able to check an eForms XSD import and then import eForms XSD fields as a task. | API-FIELDS-REGISTRY-11, 12; `fields_registry/entrypoints/api/routes.py` |
| REQ-API-043 | A client shall be able to generate conceptual mapping rules from the structural elements. | API-FIELDS-REGISTRY-13; `fields_registry/entrypoints/api/routes.py` |

## Conceptual mapping

| id | requirement | trace |
|---|---|---|
| REQ-API-050 | A client shall be able to create, list, read, update, delete and clone conceptual mapping rules, and assign a rule to mapping packages. | API-CONCEPTUAL-MAPPING-RULES-01…06, 18; `conceptual_mapping_rule/entrypoints/api/routes.py` |
| REQ-API-051 | A client shall be able to read and add editorial, feedback and mapping notes on a rule. | API-CONCEPTUAL-MAPPING-RULES-08…13; `conceptual_mapping_rule/entrypoints/api/routes.py` |
| REQ-API-052 | A client shall be able to read the review status values, read and set a rule's review status, and list the structural elements used by rules. | API-CONCEPTUAL-MAPPING-RULES-14…17; `conceptual_mapping_rule/entrypoints/api/routes.py` |
| REQ-API-053 | A client shall be able to generate SPARQL ASK assertion queries from the rules (task) and SHACL shapes from the rules. | API-CONCEPTUAL-MAPPING-RULES-07, 19; `conceptual_mapping_rule/entrypoints/api/routes.py` |
| REQ-API-054 | A client shall be able to list conceptual mapping group ids. | API-CONCEPTUAL-MAPPING-GROUP-01; `conceptual_mapping_group/entrypoints/api/routes.py` |
| REQ-API-055 | A client shall be able to manage mapping rule registries (CRUD). | API-MAPPING-RULE-REGISTRIES-01…05; `mapping_rule_registry/entrypoints/api/routes.py` |

## Technical mapping

| id | requirement | trace |
|---|---|---|
| REQ-API-060 | A client shall be able to manage generic triple map fragments (CRUD), set their mapping packages, and read their transformation history. | API-GENERIC-TRIPLE-MAP-FRAGMENTS-01…07; `triple_map_fragment/entrypoints/api/routes_for_generic.py` |
| REQ-API-061 | A client shall be able to manage package-specific triple map fragments (CRUD) and set their mapping package. | API-SPECIFIC-TRIPLE-MAP-FRAGMENTS-01…06; `triple_map_fragment/entrypoints/api/routes_for_specific.py` |
| REQ-API-062 | A client shall be able to transform one test data file with one generic or specific triple map and read the transformation history of a test data file. | API-TEST-DATA-SUITES-16, 17, 19; `test_data_suite/entrypoints/api/routes.py` |
| REQ-API-063 | A client shall be able to transform test data in bulk and run SPARQL validation on it, as tasks. | API-TEST-DATA-SUITES-13, 14; `test_data_suite/entrypoints/api/routes.py` |
| REQ-API-064 | A client shall be able to manage triple map registries (CRUD). | API-TRIPLE-MAP-REGISTRIES-01…05; `triple_map_registry/entrypoints/api/routes.py` |

## Quality control

| id | requirement | trace |
|---|---|---|
| REQ-API-070 | A client shall be able to manage SPARQL test suites and their query files (CRUD), list all SPARQL files of a project, assign suites to mapping packages and import suites (task). | API-SPARQL-TEST-SUITES-01…13; `sparql_test_suite/entrypoints/api/routes.py` |
| REQ-API-071 | A client shall be able to manage SHACL test suites and their shape files (CRUD), assign suites to mapping packages and import suites (task). | API-SHACL-TEST-SUITES-01…12; `shacl_test_suite/entrypoints/api/routes.py` |

## Mapping packages

| id | requirement | trace |
|---|---|---|
| REQ-API-080 | A client shall be able to create, list, read, update and delete mapping packages, and create a "Default" package whose title, version, EPO version and eForms SDK version are taken from the project (no resources are attached by this call). | API-MAPPING-PACKAGES-01…06; `mapping_package/entrypoints/api/routes.py` |
| REQ-API-081 | A client shall be able to import a mapping package from an archive, directly or as a task, and clear a project's imported data. | API-PACKAGE-IMPORTER-01…03; `package_importer/entrypoints/api/routes.py` |
| REQ-API-082 | A client shall be able to process a mapping package as a task: transform its test data and validate the result, producing a new package state. | API-PACKAGE-PROCESSOR-01; `package_processor/entrypoints/api/routes.py` |
| REQ-API-083 | A client shall be able to list the states of a package, read one state, the latest state and its content, and delete a state. | API-MAPPING-PACKAGES-07…11; `mapping_package/entrypoints/api/routes.py` |
| REQ-API-084 | A client shall be able to read the validation reports of a package state: summary, report tree, and XPath, SPARQL and SHACL results at state, test data suite and test data level. | API-PACKAGE-VALIDATOR-01…11; `package_validator/entrypoints/api/routes.py` |
| REQ-API-085 | An admin shall be able to read, add and delete comments on validation report rows and ask which rows have comments. | API-PACKAGE-VALIDATOR-12…15; `package_validator/entrypoints/api/routes.py` |
| REQ-API-086 | A client shall be able to export the latest or a chosen state of a package as an archive. | API-PACKAGE-EXPORTER-01, 02; `package_exporter/entrypoints/api/routes.py` |

## Other

| id | requirement | trace |
|---|---|---|
| REQ-API-090 | An admin shall be able to reset the demo environment. | API-DEMO-01; `demo/entrypoints/api/routes.py` |

Not derived (present but deprecated or diagnostic): the `/tasks/*` routes (API-TASK-01…03, marked
deprecated, duplicates of REQ-API-032, 053, 063), `GET /` (API-UNTAGGED-01) and
`GET /authenticated-route` (API-UNTAGGED-03).
