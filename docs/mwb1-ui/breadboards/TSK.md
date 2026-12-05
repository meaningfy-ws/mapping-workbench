# Breadboard: TSK

Places are screens (ids from [index.md](../index.md)); affordances in `[brackets]`; `→` is a
connection. API side effects in parentheses.

## Entry points

- SHELL-01 [Process Monitor] → TSK-01
- Every page that starts a background task (PRJ-01 [Cleanup], PRJ-02 [Create] with import, package
  import/processing, test data import/transform, term discovery, CM assertion generation) puts a
  task in TSK-01; none of them links to TSK-01 — the user must open it from the menu.
- TSK-02, TSK-03, TSK-04: no entry point (URL only).

## TSK-01 Activities

- TSK-01 [App] → HOME-01
- TSK-01 [Search] → TSK-01 (filtered, client side)
- TSK-01 [Refresh] → TSK-01 (list reloaded)
- TSK-01 [Delete All Tasks] → TSK-01 (all tasks removed; no confirmation)
- TSK-01 [sort Title / Created At / Start Time / Finished At / Status] → TSK-01
- TSK-01 [chevron] → TSK-01/expanded (Message) | TSK-01/warnings (Warnings)
- TSK-01 [hover status] → TSK-01/progress-popover
- TSK-01 [⋯] → TSK-01/actions
- TSK-01/actions [Cancel] (queued/running only) → TSK-01 (task cancelled; no confirmation)
- TSK-01/actions [Delete] → TSK-01 (task removed; no confirmation)

## TSK-02 / TSK-03 / TSK-04 task launchers

- TSK-02 [App] → HOME-01; [Current] ; [Cleanup] ; [Run] → TSK-02 (task started) ⇢ TSK-01
- TSK-03 [App] → HOME-01; [Current] / [All] ; [Run] → TSK-03 (task started) ⇢ TSK-01
- TSK-04 [App] → HOME-01; [Current] ; [Run] → TSK-04 (task started) ⇢ TSK-01

`⇢` = the result is only visible by opening TSK-01 from the menu.

```mermaid
flowchart LR
  SHELL[SHELL-01] -->|Process Monitor| T1[TSK-01 Activities]
  T2[TSK-02 Generate CM assertions] -. task .-> T1
  T3[TSK-03 Terms validator] -. task .-> T1
  T4[TSK-04 Transform test data] -. task .-> T1
  PRJ[PRJ-01 Cleanup / PRJ-02 Create] -. task .-> T1
  URL((URL only)) --> T2 & T3 & T4
```
