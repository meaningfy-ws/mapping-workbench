# VMR-02 Create value mapping resource collection

| | |
|---|---|
| Route | `/app/value-mapping-resources/create` |
| Reached from | VMR-01.E04 "Add" |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/value-mapping-resources/create.js:18@6cb1672c`; form `mapping_workbench/frontend/src/sections/app/file-manager/file-collection-edit-form.js:28@6cb1672c` (same as TDS-02) |
| Images | `img/VMR-02.png`, `img/VMR-02-validation.png`, `img/VMR-02-created.png` |
| Capture | [`captures/VMR-02.json`](../../captures/VMR-02.json) |

![VMR-02](../../img/VMR-02.png)

## Purpose

Create an empty collection for value-mapping files and choose its mapping packages.

## Regions

Back link; card "Create Value Mapping Resources" (Title, Description, Mapping Packages list);
Create, Cancel.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| VMR-02.E01 | top | link | ← Value Mapping Resources | navigate | — | VMR-01 |
| VMR-02.E02 | form | text input `title` | Title * | required, ≤ 255 | — | — |
| VMR-02.E03 | form | textarea `description` | Description | ≤ 2048 | — | — |
| VMR-02.E04 | form | checkbox | All Packages | toggle all | — | — |
| VMR-02.E05 | form | checkbox per package | Package eForms all subtypes, SDK v1.13, ePO 4.0.0 | `refers_to_mapping_package_ids` | — | — |
| VMR-02.E06 | actions | submit | Create | creates, toast "Value Mapping Resources created" | `POST /resource_collections` | VMR-01 `?id=<new>` |
| VMR-02.E07 | actions | link button | Cancel | navigate | — | VMR-01 |

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/VMR-02.png` | empty form |
| validation | `img/VMR-02-validation.png` | browser "Please fill out this field." on Title |
| created | `img/VMR-02-created.png` | "ZZ capture VMR collection" created (`POST` 201, id `6b141950eb687b428af7e307`), back on VMR-01 |

## Observations

- Singular and plural are the same: the card says "Create Value Mapping Resources" (`SECTION_ITEM_TITLE`
  = "Value Mapping Resources", `api/resource-collections/index.js:8`).
- As TDS-02: lands on the list, not on the new collection's file manager.

Check: 37 interactive nodes = 9 page + 28 shell.

Detail: the default capture lists 37 interactive nodes: 9 page nodes (matched to E01–E07) and 28
shell nodes (SHELL-01).
