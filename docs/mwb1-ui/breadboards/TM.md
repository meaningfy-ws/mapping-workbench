# Breadboard: TM Triple maps

Places are screens (ids from [index.md](../index.md)); affordances in `[brackets]`; `→` is a
connection; `⟲` stays on the place. Dialogs and tabs are sub-places `<ID>/<state>`.

## Entry

- SHELL-01 [Technical Mappings] (stepper and side rail) → TM-01
- HOME-01 [Implement] → TM-01
- VMR list [Mapping Rules] (tab) → TM-01

## TM-01 List

- TM-01 [Mapping Rules] ⟲ · [Vocabulary Resources] → `/app/value-mapping-resources` (VMR)
- TM-01 [Search] [magnifier] [×] ⟲ (client side, URI only)
- TM-01 [Upload] → TM-01/upload [Format] [dropzone] [Upload] → (POST per file) → TM-01 reload · [×] → TM-01
- TM-01 [Add] → TM-02
- TM-01 [URI] [Created] (sort) ⟲ · [rows per page] [pages] ⟲
- TM-01 [chevron] → TM-01/expanded (content, read only) ⟲
- TM-01 hover [pencil] → TM-01/packages-dialog [All Packages] [package…] [Update] → (PATCH) → TM-01
- TM-01 […] → TM-01/row-menu
  - [Edit] → TM-03
  - [Delete] → TM-01/delete-confirm [No] → TM-01 · [Yes] → (DELETE) → TM-01 reload

## TM-02 Create

- TM-02 [← Triple Map Fragments] → TM-01
- TM-02 [URI] [Format] [All Packages] [package…] [content]
- TM-02 [Validate] ⟲ (TTL syntax message)
- TM-02 [Create] → (POST) → TM-01 (`?id=`) · invalid → TM-02/empty-submit ⟲
- TM-02 [Cancel] → TM-01

## TM-03 Edit and test

- TM-03 [← Triple Map Fragments] → TM-01
- TM-03 [Edit Triple Map Fragment] ⟲ · [Test Triple Map Fragment] → TM-03/test-tab · [Triple Map Editor (experimental)] → TM-03/editor-tab
- TM-03 (edit) [URI] [Format] [packages] [content] [Update] → (PATCH) ⟲ · [Validate] → TM-03/validate ⟲ · [Cancel] → TM-01
- TM-03/test-tab [Use only this Triple Map Fragment] [Select Test Data] [Mapping Package] [Test Data Content] [RDF Result] [Show Compare] [Transform Date]
- TM-03 [Update and Transform] → (PATCH, then transform: writes the test data file's RDF and the run history) → TM-03/test-tab ⟲
- TM-03/editor-tab [Form | Code] [Triple Map URI] [+] [Add ▾ Subject | Predicate | Source] [Show File] [Elements with Conceptual Mappings] [Update] → (PATCH) ⟲ · [Validate] ⟲ · [Cancel] → TM-01

## TM-04 View

- (no inbound connection: the list has no View action; URL only)
- TM-04 [← Triple Map Fragments] → TM-01 · [Details] ⟲ (empty)

## Connections leaving the area

- TM-01 → VMR (tab).
- TM-03 reads test data files (TDS), mapping packages (PKG) and the structural-element tree with CM
  usage (FN/CM) but links to none of them.

## Reachability

All TM places are reachable from the shell except TM-04 (URL only).
