# Screen catalogue

One row per screen. Source files are under `mapping_workbench/frontend/src/pages/` (code at
`6cb1672c`). Status: `todo` → `captured` → `documented` → `reviewed`. Reach: **menu** (side menu or
stepper), **link** (only from another page), **url** (not linked anywhere found so far), **auth**
(logged-out pages).

Check (phase 1): 129 page files = 127 screen files below + `_app.js` and `_document.js` (framework
files, no screen). `HOME-01` covers 2 files. `api/auth/[...nextauth].js` is a Next.js API route
(not a page). The HTTP API has its own catalogue: [api/index.md](api/index.md) (screen `API-01` is
the Swagger UI).

## HOME and SHELL

| id | route | source | reach | status |
|---|---|---|---|---|
| [HOME-01](areas/HOME/HOME-01-home.md) | `/`, `/app` | `index.js`, `app/index.js` | menu | documented |
| [SHELL-01](areas/SHELL/SHELL-01-app-shell.md) | (layout of every app page) | `../layouts/app/**` | — | documented |
| [SHELL-02](areas/SHELL/SHELL-02-login.md) | `/auth/jwt/login` | `auth/jwt/login.js` | auth | documented |
| [SHELL-03](areas/SHELL/SHELL-03-register.md) | `/auth/jwt/register` | `auth/jwt/register.js` | auth | documented |
| [SHELL-04](areas/SHELL/SHELL-04-error-pages.md) | `/404`, unknown routes | `404.js` | url | documented |
| [SHELL-05](areas/SHELL/SHELL-04-error-pages.md) | `/401` | `401.js` | url | documented |
| [SHELL-06](areas/SHELL/SHELL-04-error-pages.md) | `/424` | `424.js` | url | documented |
| [SHELL-07](areas/SHELL/SHELL-04-error-pages.md) | `/500` | `500.js` | url | documented |
| [SHELL-08](areas/SHELL/SHELL-04-error-pages.md) | `/under-construction` | `under-construction.js` | url | documented |
| [SHELL-09](areas/SHELL/SHELL-09-google-callback.md) | `/auth/callback/google` | `auth/callback/google/index.js` | auth | documented (no Google client: blank page, FIND-138) |
| API-01 | Swagger UI `http://localhost:8000/api/v1/docs` | backend | url | documented (224 operations, 28 tags; [api/index.md](api/index.md), REQ-API-001..090) |

## PRJ Projects

| id | route | source | reach | status |
|---|---|---|---|---|
| [PRJ-01](areas/PRJ/PRJ-01-projects-list.md) | `/app/projects` | `app/projects/index.js` | link (admin) | documented |
| [PRJ-02](areas/PRJ/PRJ-02-project-create.md) | `/app/projects/create` | `app/projects/create.js` | link | documented (create not submitted: it switches the session project) |
| [PRJ-03](areas/PRJ/PRJ-03-project-edit.md) | `/app/projects/[id]/edit` | `app/projects/[id]/edit.js` | link (Project Setup) | documented |
| [PRJ-04](areas/PRJ/PRJ-04-project-view.md) | `/app/projects/[id]/view` | `app/projects/[id]/view.js` | link | documented |

## TDS Test data suites (stage: Source & Target)

| id | route | source | reach | status |
|---|---|---|---|---|
| [TDS-01](areas/TDS/TDS-01-test-data-suites.md) | `/app/test-data-suites` | `app/test-data-suites/index.js` | menu | documented |
| [TDS-02](areas/TDS/TDS-02-create-test-data-suite.md) | `/app/test-data-suites/create` | `app/test-data-suites/create.js` | link | documented |
| [TDS-03](areas/TDS/TDS-03-edit-test-data-suite.md) | `/app/test-data-suites/[id]/edit` | `app/test-data-suites/[id]/edit.js` | link | documented |
| [TDS-04](areas/TDS/TDS-04-view-test-data-suite.md) | `/app/test-data-suites/[id]/view` | `app/test-data-suites/[id]/view.js` | link | documented |
| [TDS-05](areas/TDS/TDS-05-resource-manager.md) | `/app/test-data-suites/[id]/resource-manager` | `app/test-data-suites/[id]/resource-manager/index.js` | link (via TDS-03) | documented |
| [TDS-06](areas/TDS/TDS-06-create-test-data-file.md) | `/app/test-data-suites/[id]/resource-manager/create` | `…/resource-manager/create.js` | link | documented |
| [TDS-07](areas/TDS/TDS-07-edit-test-data-file.md) | `/app/test-data-suites/[id]/resource-manager/[fid]/edit` | `…/resource-manager/[fid]/edit.js` | link | documented (XML and its RDF) |
| [TDS-08](areas/TDS/TDS-08-view-test-data-file.md) | `/app/test-data-suites/[id]/resource-manager/[fid]/view` | `…/resource-manager/[fid]/view.js` | url | partial (shows the suite, FIND-106) |
| [TDS-09](areas/TDS/TDS-09-transform-test-data.md) | `/app/test-data-suites/tasks/transform-test-data` | `app/test-data-suites/tasks/transform-test-data.js` | url | partial (Run not clicked: no confirm) |

## ONT Ontology files, terms, namespaces (stage: Source & Target)

| id | route | source | reach | status |
|---|---|---|---|---|
| [ONT-01](areas/ONT/ONT-01-ontology-files.md) | `/app/ontology-files` | `app/ontology-files/index.js` | link | documented |
| [ONT-02](areas/ONT/ONT-02-ontology-terms.md) | `/app/ontology-terms` | `app/ontology-terms/index.js` | link | documented |
| [ONT-03](areas/ONT/ONT-03-term-create.md) | `/app/ontology-terms/create` | `app/ontology-terms/create.js` | url (no link, FIND-038) | documented |
| [ONT-04](areas/ONT/ONT-04-term-edit.md) | `/app/ontology-terms/[id]/edit` | `app/ontology-terms/[id]/edit.js` | link | documented |
| [ONT-05](areas/ONT/ONT-05-term-view.md) | `/app/ontology-terms/[id]/view` | `app/ontology-terms/[id]/view.js` | url (no link, FIND-038) | documented |
| [ONT-06](areas/ONT/ONT-06-namespaces.md) | `/app/ontology-namespaces` | `app/ontology-namespaces/index.js` | link | documented |
| [ONT-07](areas/ONT/ONT-07-namespace-create.md) | `/app/ontology-namespaces/create` | `app/ontology-namespaces/create.js` | url (FIND-044) | documented |
| [ONT-08](areas/ONT/ONT-08-namespace-edit.md) | `/app/ontology-namespaces/[id]/edit` | `app/ontology-namespaces/[id]/edit.js` | link | documented |
| [ONT-09](areas/ONT/ONT-09-namespace-view.md) | `/app/ontology-namespaces/[id]/view` | `app/ontology-namespaces/[id]/view.js` | link | documented |
| [ONT-10](areas/ONT/ONT-10-custom-namespaces.md) | `/app/ontology-namespaces-custom` | `app/ontology-namespaces-custom/index.js` | link | documented |
| [ONT-11](areas/ONT/ONT-11-custom-namespace-create.md) | `/app/ontology-namespaces-custom/create` | `app/ontology-namespaces-custom/create.js` | link | documented |
| [ONT-12](areas/ONT/ONT-12-custom-namespace-edit.md) | `/app/ontology-namespaces-custom/[id]/edit` | `app/ontology-namespaces-custom/[id]/edit.js` | url (FIND-044) | documented |

## FN Fields and nodes (stage: Elements Definition)

| id | route | source | reach | status |
|---|---|---|---|---|
| [FN-01](areas/FN/FN-01-fields-overview.md) | `/app/fields-and-nodes/overview` | `app/fields-and-nodes/overview/index.js` | menu (stepper) | documented |
| [FN-02](areas/FN/FN-02-element-create.md) | `/app/fields-and-nodes/overview/create` | `app/fields-and-nodes/overview/create.js` | link | documented |
| [FN-03](areas/FN/FN-03-element-edit.md) | `/app/fields-and-nodes/overview/[id]/edit` | `app/fields-and-nodes/overview/[id]/edit.js` | link | documented |
| [FN-04](areas/FN/FN-04-element-view.md) | `/app/fields-and-nodes/overview/[id]/view` | `app/fields-and-nodes/overview/[id]/view.js` | link | documented |
| [FN-05](areas/FN/FN-05-sdk-import.md) | `/app/fields-and-nodes/overview/import` | `app/fields-and-nodes/overview/import.js` | link | documented (import not run) |
| [FN-06](areas/FN/FN-06-define-element.md) | `/app/fields-and-nodes/develop` | `app/fields-and-nodes/develop/index.js` | menu (side) | documented (Save not run) |
| [FN-07](areas/FN/FN-07-define-element-file.md) | `/app/fields-and-nodes/develop/[id]` | `app/fields-and-nodes/develop/[id]/index.js` | url (FIND-097) | documented |
| [FN-08](areas/FN/FN-08-tree-view.md) | `/app/fields-and-nodes/tree-view` | `app/fields-and-nodes/tree-view/index.js` | link | documented |

## CM Conceptual mapping rules (stage: Conceptual Mappings)

| id | route | source | reach | status |
|---|---|---|---|---|
| [CM-01](areas/CM/CM-01-overview.md) | `/app/conceptual-mapping-rules/overview` | `app/conceptual-mapping-rules/overview/index.js` | menu (stepper) | documented (17 states; rule model table) |
| [CM-02](areas/CM/CM-02-create.md) | `/app/conceptual-mapping-rules/overview/create` | `app/conceptual-mapping-rules/overview/create.js` | link | documented |
| [CM-03](areas/CM/CM-03-edit.md) | `/app/conceptual-mapping-rules/[id]/edit` | `app/conceptual-mapping-rules/[id]/edit.js` | link | documented |
| [CM-04](areas/CM/CM-04-view.md) | `/app/conceptual-mapping-rules/[id]/view` | `app/conceptual-mapping-rules/[id]/view.js` | link | documented (empty page, FIND-121) |
| [CM-05](areas/CM/CM-05-develop.md) | `/app/conceptual-mapping-rules/develop` | `app/conceptual-mapping-rules/develop/index.js` | menu (side) | documented |
| [CM-06](areas/CM/CM-06-review.md) | `/app/conceptual-mapping-rules/review` | `app/conceptual-mapping-rules/review/index.js` | link | documented |
| [CM-07](areas/CM/CM-07-groups.md) | `/app/conceptual-mapping-rules/groups` | `app/conceptual-mapping-rules/groups/index.js` | url (FIND-125) | documented (empty prototype) |
| [CM-08](areas/CM/CM-08-generate-cm-assertions-queries.md) | `/app/conceptual-mapping-rules/tasks/generate-cm-assertions-queries` | `app/conceptual-mapping-rules/tasks/generate-cm-assertions-queries.js` | link | partial (Run not clicked: deletes the imported queries, FIND-124) |

## TM Triple maps (stage: Technical Mappings)

| id | route | source | reach | status |
|---|---|---|---|---|
| [TM-01](areas/TM/TM-01-triple-maps-list.md) | `/app/triple-map-fragments` | `app/triple-map-fragments/index.js` | menu | documented |
| [TM-02](areas/TM/TM-02-triple-map-create.md) | `/app/triple-map-fragments/create` | `app/triple-map-fragments/create.js` | link | documented |
| [TM-03](areas/TM/TM-03-triple-map-edit.md) | `/app/triple-map-fragments/[id]/edit` | `app/triple-map-fragments/[id]/edit.js` | link | documented ("Update and Transform" not run) |
| [TM-04](areas/TM/TM-04-triple-map-view.md) | `/app/triple-map-fragments/[id]/view` | `app/triple-map-fragments/[id]/view.js` | url (FIND-098) | documented |

## VMR Value mapping resources (stage: Technical Mappings)

| id | route | source | reach | status |
|---|---|---|---|---|
| [VMR-01](areas/VMR/VMR-01-value-mapping-resources.md) | `/app/value-mapping-resources` | `app/value-mapping-resources/index.js` | link | documented |
| [VMR-02](areas/VMR/VMR-02-create-value-mapping-resource.md) | `/app/value-mapping-resources/create` | `app/value-mapping-resources/create.js` | link | documented |
| [VMR-03](areas/VMR/VMR-03-edit-value-mapping-resource.md) | `/app/value-mapping-resources/[id]/edit` | `app/value-mapping-resources/[id]/edit.js` | link | documented |
| [VMR-04](areas/VMR/VMR-04-view-value-mapping-resource.md) | `/app/value-mapping-resources/[id]/view` | `app/value-mapping-resources/[id]/view.js` | url | documented (broken, FIND-107) |
| [VMR-05](areas/VMR/VMR-05-resource-manager.md) | `/app/value-mapping-resources/[id]/resource-manager` | `…/resource-manager/index.js` | link | documented |
| [VMR-06](areas/VMR/VMR-06-create-resource-file.md) | `/app/value-mapping-resources/[id]/resource-manager/create` | `…/resource-manager/create.js` | link | documented |
| [VMR-07](areas/VMR/VMR-07-edit-resource-file.md) | `/app/value-mapping-resources/[id]/resource-manager/[fid]/edit` | `…/resource-manager/[fid]/edit.js` | link | documented |
| [VMR-08](areas/VMR/VMR-08-view-resource-file.md) | `/app/value-mapping-resources/[id]/resource-manager/[fid]/view` | `…/resource-manager/[fid]/view.js` | url | documented (broken, FIND-107) |

## SPQ SPARQL test suites (stage: Quality Control)

| id | route | source | reach | status |
|---|---|---|---|---|
| [SPQ-01](areas/SPQ/SPQ-01-sparql-test-suites.md) | `/app/sparql-test-suites` | `app/sparql-test-suites/index.js` | menu | documented |
| [SPQ-02](areas/SPQ/SPQ-02-sparql-test-suite-create.md) | `/app/sparql-test-suites/create` | `app/sparql-test-suites/create.js` | link | documented |
| [SPQ-03](areas/SPQ/SPQ-03-sparql-test-suite-edit.md) | `/app/sparql-test-suites/[id]/edit` | `app/sparql-test-suites/[id]/edit.js` | link | documented |
| [SPQ-04](areas/SPQ/SPQ-04-sparql-test-suite-view.md) | `/app/sparql-test-suites/[id]/view` | `app/sparql-test-suites/[id]/view.js` | url (FIND-080) | documented |
| [SPQ-05](areas/SPQ/SPQ-05-sparql-resource-manager.md) | `/app/sparql-test-suites/[id]/resource-manager` | `…/resource-manager/index.js` | link | documented (shared file-manager components listed here) |
| [SPQ-06](areas/SPQ/SPQ-06-sparql-query-create.md) | `/app/sparql-test-suites/[id]/resource-manager/create` | `…/resource-manager/create.js` | link | documented |
| [SPQ-07](areas/SPQ/SPQ-07-sparql-query-edit.md) | `/app/sparql-test-suites/[id]/resource-manager/[fid]/edit` | `…/resource-manager/[fid]/edit.js` | link | documented |
| [SPQ-08](areas/SPQ/SPQ-08-sparql-query-view.md) | `/app/sparql-test-suites/[id]/resource-manager/[fid]/view` | `…/resource-manager/[fid]/view.js` | url (FIND-079) | documented |

## SHC SHACL test suites (stage: Quality Control)

| id | route | source | reach | status |
|---|---|---|---|---|
| [SHC-01](areas/SHC/SHC-01-shacl-test-suites.md) | `/app/shacl-test-suites` | `app/shacl-test-suites/index.js` | link | documented |
| [SHC-02](areas/SHC/SHC-02-shacl-test-suite-create.md) | `/app/shacl-test-suites/create` | `app/shacl-test-suites/create.js` | link | documented |
| [SHC-03](areas/SHC/SHC-03-shacl-test-suite-edit.md) | `/app/shacl-test-suites/[id]/edit` | `app/shacl-test-suites/[id]/edit.js` | link | documented |
| [SHC-04](areas/SHC/SHC-04-shacl-test-suite-view.md) | `/app/shacl-test-suites/[id]/view` | `app/shacl-test-suites/[id]/view.js` | url (FIND-080) | documented |
| [SHC-05](areas/SHC/SHC-05-shacl-resource-manager.md) | `/app/shacl-test-suites/[id]/resource-manager` | `…/resource-manager/index.js` | link | documented |
| [SHC-06](areas/SHC/SHC-06-shacl-shape-create.md) | `/app/shacl-test-suites/[id]/resource-manager/create` | `…/resource-manager/create.js` | link | documented |
| [SHC-07](areas/SHC/SHC-07-shacl-shape-edit.md) | `/app/shacl-test-suites/[id]/resource-manager/[fid]/edit` | `…/resource-manager/[fid]/edit.js` | link | documented |
| [SHC-08](areas/SHC/SHC-08-shacl-shape-view.md) | `/app/shacl-test-suites/[id]/resource-manager/[fid]/view` | `…/resource-manager/[fid]/view.js` | url (FIND-079) | documented |

## PKG Mapping packages, states and validation reports (stage: Mapping Packages)

| id | route | source | reach | status |
|---|---|---|---|---|
| [PKG-01](areas/PKG/PKG-01-mapping-packages.md) | `/app/mapping-packages` | `app/mapping-packages/index.js` | menu | documented |
| [PKG-02](areas/PKG/PKG-02-mapping-package-create.md) | `/app/mapping-packages/create` | `app/mapping-packages/create.js` | link | documented |
| [PKG-03](areas/PKG/PKG-03-mapping-package-edit.md) | `/app/mapping-packages/[id]/edit` | `app/mapping-packages/[id]/edit.js` | link | documented |
| [PKG-04](areas/PKG/PKG-04-mapping-package-view.md) | `/app/mapping-packages/[id]/view` | `app/mapping-packages/[id]/view.js` | link | documented |
| [PKG-05](areas/PKG/PKG-05-mapping-package-import.md) | `/app/mapping-packages/import` | `app/mapping-packages/import.js` | link | documented (upload described from the code) |
| [PKG-06](areas/PKG/PKG-06-mapping-package-states.md) | `/app/mapping-packages/[id]/states` | `app/mapping-packages/[id]/states/index.js` | link | partial (crashes, FIND-145; states listed via PKG-04) |
| [PKG-07](areas/PKG/PKG-07-mapping-package-state-view.md) | `/app/mapping-packages/[id]/states/[sid]/view` | `app/mapping-packages/[id]/states/[sid]/view.js` | link | documented (runs 3 and 4) |

## TSK Process monitor (tasks)

| id | route | source | reach | status |
|---|---|---|---|---|
| [TSK-01](areas/TSK/TSK-01-activities.md) | `/app/tasks` | `app/tasks/index.js` | menu | documented |
| [TSK-02](areas/TSK/TSK-02-generate-cm-assertions-queries.md) | `/app/tasks/generate_cm_assertions_queries` | `app/tasks/generate_cm_assertions_queries/index.js` | url (not linked) | documented |
| [TSK-03](areas/TSK/TSK-03-terms-validator.md) | `/app/tasks/terms_validator` | `app/tasks/terms_validator/index.js` | url (not linked) | documented |
| [TSK-04](areas/TSK/TSK-04-transform-test-data.md) | `/app/tasks/transform_test_data` | `app/tasks/transform_test_data/index.js` | url (not linked) | documented |

## ADM Users, authorization, demo config, account

| id | route | source | reach | status |
|---|---|---|---|---|
| [ADM-01](areas/ADM/ADM-01-users-list.md) | `/app/users` | `app/users/index.js` | link | documented (template, fake data) |
| [ADM-02](areas/ADM/ADM-02-user-details.md) | `/app/users/[customerId]` | `app/users/[customerId]/index.js` | link | documented (template, fake data) |
| [ADM-03](areas/ADM/ADM-03-user-edit.md) | `/app/users/[customerId]/edit` | `app/users/[customerId]/edit.js` | link | documented (template, fake data) |
| [ADM-04](areas/ADM/ADM-04-authorization.md) | `/app/authorization` | `app/authorization/index.js` | link (admin) | documented (real user admin; 10 states incl. new user) |
| [ADM-05](areas/ADM/ADM-05-demo-config.md) | `/app/demo-config` | `app/demo-config/index.js` | link (admin) | documented |
| [ADM-06](areas/ADM/ADM-06-account.md) | `/app/account` | `app/account/index.js` | url (Profile disabled) | documented (template) |

## OTH Not reachable from the shell (template leftovers, experiments)

| id | route | source | reach | status |
|---|---|---|---|---|
| [OTH-01](areas/OTH/OTH-01-customers-list.md) | `/app/customers` | `app/customers/index.js` | url | documented (template) |
| [OTH-02](areas/OTH/OTH-02-customer-details.md) | `/app/customers/[customerId]` | `app/customers/[customerId]/index.js` | url | documented (template) |
| [OTH-03](areas/OTH/OTH-03-customer-edit.md) | `/app/customers/[customerId]/edit` | `app/customers/[customerId]/edit.js` | url | documented (template) |
| [OTH-04](areas/OTH/OTH-04-fields-tree.md) | `/app/fields-tree` | `app/fields-tree/index.js` | url | documented (duplicate of FN-08) |
| [OTH-05](areas/OTH/OTH-05-fluree.md) | `/app/fluree` | `app/fluree/index.js` | url | documented (experiment, no backend) |
| [OTH-06](areas/OTH/OTH-06-fluree-crypt.md) | `/app/fluree-crypt` | `app/fluree-crypt/index.js` | url | documented (experiment, no backend) |
| [OTH-07](areas/OTH/OTH-07-fluree-crypt-index2.md) | `/app/fluree-crypt/index2` | `app/fluree-crypt/index2.js` | url | documented (experiment, no backend) |
| [OTH-08](areas/OTH/OTH-08-20-component-gallery.md) | `/components` | `components/index.js` | url | documented (crashes, FIND-135) |
| [OTH-09](areas/OTH/OTH-08-20-component-gallery.md) | `/components/buttons` | `components/buttons.js` | url | documented (crashes, FIND-135) |
| [OTH-10](areas/OTH/OTH-08-20-component-gallery.md) | `/components/charts` | `components/charts.js` | url | documented (crashes, FIND-135) |
| [OTH-11](areas/OTH/OTH-08-20-component-gallery.md) | `/components/colors` | `components/colors.js` | url | documented (crashes, FIND-135) |
| [OTH-12](areas/OTH/OTH-08-20-component-gallery.md) | `/components/data-display/detail-lists` | `components/data-display/detail-lists.js` | url | documented (crashes, FIND-135) |
| [OTH-13](areas/OTH/OTH-08-20-component-gallery.md) | `/components/data-display/quick-stats` | `components/data-display/quick-stats.js` | url | documented (crashes, FIND-135) |
| [OTH-14](areas/OTH/OTH-08-20-component-gallery.md) | `/components/data-display/tables` | `components/data-display/tables.js` | url | documented (crashes, FIND-135) |
| [OTH-15](areas/OTH/OTH-08-20-component-gallery.md) | `/components/forms` | `components/forms.js` | url | documented (crashes, FIND-135) |
| [OTH-16](areas/OTH/OTH-08-20-component-gallery.md) | `/components/inputs` | `components/inputs.js` | url | documented (crashes, FIND-135) |
| [OTH-17](areas/OTH/OTH-08-20-component-gallery.md) | `/components/lists/grid-lists` | `components/lists/grid-lists.js` | url | documented (crashes, FIND-135) |
| [OTH-18](areas/OTH/OTH-08-20-component-gallery.md) | `/components/lists/grouped-lists` | `components/lists/grouped-lists.js` | url | documented (crashes, FIND-135) |
| [OTH-19](areas/OTH/OTH-08-20-component-gallery.md) | `/components/modals` | `components/modals.js` | url | documented (crashes, FIND-135) |
| [OTH-20](areas/OTH/OTH-08-20-component-gallery.md) | `/components/typography` | `components/typography.js` | url | documented (crashes, FIND-135) |
| [OTH-21](areas/OTH/OTH-21-25-amplify-auth.md) | `/auth/amplify/login` | `auth/amplify/login.js` | url | documented (issuer mismatch, FIND-136) |
| [OTH-22](areas/OTH/OTH-21-25-amplify-auth.md) | `/auth/amplify/register` | `auth/amplify/register.js` | url | documented (issuer mismatch, FIND-136) |
| [OTH-23](areas/OTH/OTH-21-25-amplify-auth.md) | `/auth/amplify/confirm-register` | `auth/amplify/confirm-register.js` | url | documented (issuer mismatch, FIND-136) |
| [OTH-24](areas/OTH/OTH-21-25-amplify-auth.md) | `/auth/amplify/forgot-password` | `auth/amplify/forgot-password.js` | url | documented (issuer mismatch, FIND-136) |
| [OTH-25](areas/OTH/OTH-21-25-amplify-auth.md) | `/auth/amplify/reset-password` | `auth/amplify/reset-password.js` | url | documented (issuer mismatch, FIND-136) |
| [OTH-26](areas/OTH/OTH-26-27-auth0.md) | `/auth/auth0/login` | `auth/auth0/login.js` | url | documented (issuer mismatch, FIND-136) |
| [OTH-27](areas/OTH/OTH-26-27-auth0.md) | `/auth/auth0/callback` | `auth/auth0/callback.js` | url | documented (issuer mismatch, FIND-136) |
| [OTH-28](areas/OTH/OTH-28-29-firebase.md) | `/auth/firebase/login` | `auth/firebase/login.js` | url | documented (issuer mismatch, FIND-136) |
| [OTH-29](areas/OTH/OTH-28-29-firebase.md) | `/auth/firebase/register` | `auth/firebase/register.js` | url | documented (issuer mismatch, FIND-136) |
| [OTH-30](areas/OTH/OTH-30-oauth2-login.md) | `/auth/oauth2/login` | `auth/oauth2/login.js` | url | documented (crashes, FIND-137) |
| [OTH-31](areas/OTH/OTH-31-unverified.md) | `/auth/unverified` | `auth/unverified.js` | url | documented |

Count: HOME 2 files, SHELL 8 files (SHELL-01 is the layout, not a page file), PRJ 4, TDS 9,
ONT 12, FN 8, CM 8, TM 4, VMR 8, SPQ 8, SHC 8, PKG 7, TSK 4, ADM 6, OTH 31 → 127 files. ✔
