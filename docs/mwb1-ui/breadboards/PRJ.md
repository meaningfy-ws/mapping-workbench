# Breadboard: PRJ

Places are screens (ids from [index.md](../index.md)); affordances in `[brackets]`; `→` is a
connection. API side effects in parentheses.

## Entry points (from other areas)

- SHELL-01 [View Projects] (admin) → PRJ-01
- SHELL-01 [Create Project] → PRJ-02
- SHELL-01 [Project Setup] → PRJ-03 (session project)
- HOME-01 [creating a project] → PRJ-02

## PRJ-01 Projects list

- PRJ-01 [App] → HOME-01
- PRJ-01 [Search by Project Title] → PRJ-01 (filtered, client side)
- PRJ-01 [Add] → PRJ-02
- PRJ-01 [sort Title / Description / Version / Created] → PRJ-01
- PRJ-01 [chevron] → PRJ-01/expanded (source schema, target ontology)
- PRJ-01 [⋯] → PRJ-01/actions
- PRJ-01/actions [Select] → HOME-01 (session project set on the server; page reload)
- PRJ-01/actions [Cleanup] → PRJ-01 (cleanup task started, no confirmation; task visible in TSK-01)
- PRJ-01/actions [View] → PRJ-04
- PRJ-01/actions [Edit] → PRJ-03
- PRJ-01/actions [Delete] → PRJ-01/delete-confirm
- PRJ-01/delete-confirm [No] → PRJ-01
- PRJ-01/delete-confirm [Yes] → HOME-01 (project record deleted; reload)

## PRJ-02 Create project

- PRJ-02 [Overview] → HOME-01
- PRJ-02 [Type] → PRJ-02/type-menu → PRJ-02 (XML or XML (eForms))
- PRJ-02 [Import eForms XSD] → PRJ-02/eforms-import ([SDK Version(s)], [GitHub Repository URL])
- PRJ-02 [Create] → PRJ-02/empty-submit (no title) | version-check errors (import ticked, bad versions)
- PRJ-02 [Create] → HOME-01 (project created; Default package, fields import task and term discovery
  task as ticked; **session project switched to the new project**; reload)
- PRJ-02 [Cancel] → PRJ-01

## PRJ-03 Edit project

- PRJ-03 [Projects] → PRJ-01
- PRJ-03 [Update] → PRJ-03 (saved, toast)
- PRJ-03 [Delete] → PRJ-03/delete-confirm
- PRJ-03/delete-confirm [No] → PRJ-03
- PRJ-03/delete-confirm [Yes] → HOME-01 (deleted; reload)
- PRJ-03 [Cancel] → PRJ-01

## PRJ-04 View project

- PRJ-04 [Projects] → PRJ-01
- PRJ-04 [Details] → PRJ-04
- PRJ-04 [Edit] → PRJ-03
- PRJ-04 [Delete] → PRJ-01 (deleted at once, no confirmation)

```mermaid
flowchart LR
  SHELL[SHELL-01] -->|View Projects| L[PRJ-01 list]
  SHELL -->|Create Project| C[PRJ-02 create]
  SHELL -->|Project Setup| E[PRJ-03 edit]
  HOME[HOME-01] -->|creating a project| C
  L -->|Add| C
  L -->|View| V[PRJ-04 view]
  L -->|Edit| E
  L -->|Select / Delete| HOME
  L -->|Cleanup| TSK[TSK-01 task]
  C -->|Create| HOME
  C -->|Cancel| L
  E -->|Delete| HOME
  E -->|Cancel / Projects| L
  V -->|Edit| E
  V -->|Delete| L
```
