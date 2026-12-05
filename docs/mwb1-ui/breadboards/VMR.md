# Breadboard: VMR (value mapping resources)

Places are screens; affordances in `[brackets]`; `→` is a connection; `↺` stays on the place.

## Entry points

- TM pages [Vocabulary Resources] tab → VMR-01 (no sidebar entry)
- HOME-01 [Add] (step 10) → VMR-01 · HOME-01 [Review] (step 14) → VMR-01 (FIND-003)
- (none) → VMR-04, VMR-08: URL only

## VMR-01 Value mapping resources ("Vocabulary Resources")

- [Mapping Rules] → `/app/triple-map-fragments` (TM) · [Vocabulary Resources] ↺
- [Search] ↺ · [Title] [Created] sort ↺ · [pager] ↺
- [Add] → VMR-02
- [select row] + [To Packages] → VMR-01/to-packages: [Assign] → VMR-01
- [chevron] → VMR-01/expanded: file [Edit] → VMR-07
- [… ] → VMR-01/row-menu:
  - [Upload] → VMR-01/row-upload: [Format] [dropzone] [Upload] ↺ · [×]
  - [Assets] → VMR-05
  - [Edit] → VMR-03
  - [Delete] → VMR-01/confirm → [Yes] → VMR-01 (full reload) · [No] ↺

## VMR-02 Create collection

- [← Value Mapping Resources] → VMR-01 · [Cancel] → VMR-01
- [Title] [Description] [All Packages] [package…] [Create] → VMR-01 (`?id=` new)

## VMR-03 Edit collection

- [← Value Mapping Resources] → VMR-01 · [Cancel] → VMR-01
- [Title] [Description] [Update] ↺ · [Resources] → VMR-05

## VMR-04 View collection

- [← Value Mapping Resources] → VMR-01 · [Details] ↺
- [Edit] ↺ (broken: no navigation) · [Delete] ↺ (broken: throws)

## VMR-05 Resource manager

- [App] → HOME-01 · [Value Mapping Resources] → VMR-01
- [Upload] → VMR-05/upload: [Format] [dropzone] [Upload] ↺ · [×]
- [Add] → VMR-06
- [grid] [list] ↺ · [pager] ↺ (server paging)
- [file title / icon] → VMR-07
- [⋮] → VMR-05/item-menu: [Copy Link] ↺ (no-op) · [Edit] → VMR-07 · [Delete] ↺ (no confirmation)

## VMR-06 Create file

- [← Resource Files] → VMR-05 · [Cancel] → VMR-01
- [Title] [Description] [Path] [Filename] [Format] [Content] [Upload File] [Create] → VMR-05 (`?fid=` new)

## VMR-07 Edit file

- [← Resource Files] → VMR-05 · [Cancel] → VMR-01
- [Title] [Description] [Path] [Filename] [Format] [Content] [Upload File] [Update] ↺

## VMR-08 View file (shows the collection)

- [← Value Mapping Resources] → VMR-01 · [Details] ↺ · [Edit] ↺ (broken) · [Delete] ↺ (broken)

## Reachability

All places are reachable from VMR-01 except VMR-04 and VMR-08 (URL only). VMR-05 is reachable from
VMR-01 [Assets] and VMR-03 [Resources].
