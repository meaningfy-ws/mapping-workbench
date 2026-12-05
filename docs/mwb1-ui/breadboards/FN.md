# Breadboard: FN Fields and nodes

Places are screens (ids from [index.md](../index.md)); affordances in `[brackets]`; `→` is a
connection; `⟲` stays on the place. Dialogs and popovers are sub-places `<ID>/<state>`.

## Entry

- SHELL-01 [Elements Definition] (stepper) → FN-01
- SHELL-01 [Elements Definition] (side rail) → FN-06
- HOME-01 [Specify] → FN-06; [Overview] → FN-01; [Tree View] → FN-08

## FN-01 Overview list

- FN-01 [Overview] ⟲ · [Tree View] → FN-08 · [Define] → FN-06
- FN-01 [Search] [magnifier] [×] ⟲ (client-side filter)
- FN-01 [Filter] → FN-01/filter [Type: All | Node | Field] ⟲
- FN-01 [Add] → FN-02
- FN-01 [Import eForms XSD] → FN-05
- FN-01 [Element] [Parent] [Type] (sort) ⟲ · [rows per page] [pages] ⟲
- FN-01 [chevron] → FN-01/expanded (XPaths, repeatable, types) ⟲
- FN-01 […] → FN-01/row-menu
  - [View] → FN-04
  - [Edit] → FN-03
  - [Delete] → FN-01/delete-confirm [No] → FN-01 · [Yes] → (DELETE) → FN-01 reload (navigation target is broken, see FN-01)

## FN-02 Create

- FN-02 [← Fields Overview] → FN-01
- FN-02 [SDK Element ID] [Absolute XPATH] [Relative XPATH] [Parent Node ID]
- FN-02 [Create] → (POST) → FN-01 · invalid → FN-02/empty-submit ⟲
- FN-02 [Cancel] → FN-01

## FN-03 Edit

- FN-03 [← Fields Overview] → FN-01
- FN-03 [four fields] [Update] → (PATCH) ⟲ · [Cancel] → FN-01

## FN-04 View

- FN-04 [← Fields Overview] → FN-01
- FN-04 [Details] ⟲ (no edit, delete or onward links: dead end apart from the back link)

## FN-05 Import

- FN-05 [← Fields Overview] → FN-01
- FN-05 [SDK Version(s)] [GitHub Repository URL] [Import] → (check) → FN-05/validation-errors ⟲ · or → (task) ⟲ → TSK (task list, through the shell)

## FN-06 Define

- FN-06 [Overview] → FN-01 · [Tree View] → FN-08 · [Define] ⟲
- FN-06 [Select File] → FN-06/file-select → FN-06/file-loaded
- FN-06 [XML tag/attribute] → FN-06/xpath-picked (fills Absolute xPath, Type)
- FN-06 [Parent Node] → FN-06/parent-node · [Nodes found] → FN-06/nodes-found
- FN-06 [Id] [Label] [Absolute xPath] [Type] [Save] → (POST, upsert) ⟲ · [Clear] ⟲

## FN-07 Define with a given file

- (no inbound connection: orphan route, reached only by URL)
- FN-07 [Overview] → FN-01 · [Tree View] → FN-08 · [Define] → FN-06
- FN-07 same affordances as FN-06 without [Type]; [Save] → (POST) ⟲

## FN-08 Tree view

- FN-08 [Overview] → FN-01 · [Tree View] ⟲ · [Define] → FN-06
- FN-08 [tree item] → FN-08/expanded ⟲ (no link to FN-04: dead end)

## Connections leaving the area

- FN-01 → TSK only indirectly (FN-05 starts a task; no link to it).
- None of the FN screens links to CM (rules that use an element) or to TDS (the sample files used in
  FN-06), though both are read here.

## Reachability

All FN places are reachable from the shell except FN-07 (URL only).
