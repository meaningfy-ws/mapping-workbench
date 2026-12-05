# ONT-11 Create custom namespace

| | |
|---|---|
| Route | `/app/ontology-namespaces-custom/create` |
| Reached from | ONT-06.E15 / ONT-10.E02 "Add" |
| Roles | any logged-in user |
| Source | `mapping_workbench/frontend/src/pages/app/ontology-namespaces-custom/create.js:18@6cb1672c`; form `sections/app/ontology-namespace-custom/edit-form.js:21@6cb1672c`; backend `ontology/entrypoints/api/routes.py:159@6cb1672c`, model `ontology/models/namespace.py:61-63@6cb1672c` |
| Images | [`img/ONT-11.png`](../../img/ONT-11.png), `ONT-11-empty-submit.png`, `ONT-11-invalid-uri.png`, `ONT-11-created.png` |
| Capture | [`captures/ONT-11.json`](../../captures/ONT-11.json) and one per state |

![ONT-11](../../img/ONT-11.png)

## Purpose

Register a prefix → IRI pair for all projects (see ONT-10).

## Regions

Back link "Ontology Namespaces"; card "Create Custom Namespace"; action card.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| ONT-11.E01 | top | link | ← Ontology Namespaces | navigate | — | ONT-06 (`create.js:32`) |
| ONT-11.E02 | form | text input `prefix` | Prefix * | required, ≤ 255 (`edit-form.js:34-37`) | — | — |
| ONT-11.E03 | form | text input `uri` | URI | **optional** in the form (≤ 2048), but **required and must be an http(s) URL** in the backend (`namespace.py:63`) | — | — |
| ONT-11.E04 | actions | submit button | Create | posts; toast "Custom Namespace created"; then goes to the **Ontology Terms** list | `POST /ontology/namespaces_custom` `{prefix, uri}` → 201 / 422 | ONT-02 (`edit-form.js:55-58`) |
| ONT-11.E05 | actions | link | Cancel | navigate | — | ONT-10 route (`edit-form.js:122`) |

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/ONT-11.png` | empty form |
| empty-submit | `img/ONT-11-empty-submit.png` | browser "Please fill out this field." on Prefix |
| invalid-uri | `img/ONT-11-invalid-uri.png` | prefix `zzcapture2`, URI empty → toast "Request failed with status code 422 / Show details…"; nothing created |
| created | `img/ONT-11-created.png` | `zzcapture` / `http://example.com/zzcapture#` → 201, toast; redirect pending |

## Observations

- The form lets the URI be empty; the backend rejects it with a raw 422 toast and no field error.
- After create the user lands on Ontology Terms, not on the namespaces page.
- Cancel goes to the stand-alone ONT-10 route, the back link to ONT-06: two different "back" places.
- Creating a custom namespace does not add it to any project until discovery runs again (ONT-02.E08
  or a file upload), and nothing on the page says so.
- The ZZ custom namespace was deleted afterwards (ONT-10.E05).

## Check

Check: 33 interactive nodes = 5 page + 28 shell.

Default capture: 33 interactive nodes = 5 page nodes (E01–E05), all matched, + 28 shell nodes
(SHELL-01).
