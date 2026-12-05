# Breadboard: CM (conceptual mapping rules)

Places are screens (ids from [index.md](../index.md)); affordances in `[brackets]`; `→` is a
connection; `⟳` = stays on the place and writes; `⚙` = starts a background task. Shell affordances
are in [navigation.md](navigation.md).

## Entries into the area

- SHELL stepper [Conceptual Mappings] → CM-01
- SHELL side menu [Conceptual Mappings] → CM-05
- HOME-01 [Create] → CM-05; [Overview] → CM-01; [Review] → CM-06
- (none) → CM-07 (direct URL only)

## CM-01 Overview

- CM-01 [Overview] / [In development] / [In review] tabs → CM-01 / CM-05 / CM-06
- CM-01 [Search] [Filter: Terms] [Detailed View] [CM Rule Order sort] [rows per page] [pages] ⟳ (client-side only)
- CM-01 [Generate SHACL] → SHACL dialog
  - SHACL dialog [Mapping Package] [Close SHACL Shapes] [Generate] ⚙ → task "Generate SHACL Shapes" (TSK, `/app/tasks`)
- CM-01 [Add] → CM-02
- CM-01 [Generate CM Assertions Queries] → CM-08
- CM-01 row [chevron] ⟳ expand Source / Target
- CM-01 row [SDK element id] → CM-04
- CM-01 row [RML edit] → RML dialog [Triple Map Fragment] [Update content] [Format] [Content] [Update] ⟳ rule (and fragment, TM area data)
- CM-01 row [RML info] → fragment details dialog
- CM-01 row [Package edit] → packages dialog [All Packages] [package] [Update] ⟳ rule
- CM-01 row [SPARQL edit] → SPARQL dialog [SPARQL Test File Resources] [Update] ⟳ rule
- CM-01 row [Notes n] → notes dialog (read-only)
- CM-01 row [⋯] → [Edit] → CM-03; [Delete] → confirm [No] / [Yes] ⟳ → CM-01
- CM-01 [Create Conceptual Rule] (empty or loading) → CM-05 `?add=1` (add drawer open)

## CM-02 Create

- CM-02 [← Conceptual Mapping Rules] → CM-01
- CM-02 [Min/Max XSD Version] [Status] [Target Class Path] [Target Property Path] (blur ⟳ term check) [Structural Element] [XPath Condition] [Triple Map Fragment] [packages] [SPARQL Test File Resources] [notes switches, priorities, new notes]
- CM-02 [Create] → CM-01 (rule created)
- CM-02 [Clone] → error toast (422) (FIND-120)
- CM-02 [Cancel] → CM-01

## CM-03 Edit

- CM-03 [← Conceptual Mapping Rules] → CM-01
- CM-03 same fields as CM-02 + per note [Delete]
- CM-03 [Update] ⟳ CM-03
- CM-03 [Clone] → CM-03 (of the new rule)
- CM-03 [Cancel] → CM-01

## CM-04 View

- CM-04 [← Conceptual Mapping Rules] → CM-01
- CM-04 [Details] (empty) — dead end apart from the back link (FIND-121)

## CM-05 In development

- CM-05 tabs → CM-01 / CM-05 / CM-06
- CM-05 [Search Terms] [7 sort headers] [rows per page] [pages] ⟳ client-side
- CM-05 row [XQuery] → XPath Condition dialog
- CM-05 [Add] → drawer (create)
- CM-05 row [⋯] → [Edit] → drawer (edit); [Delete] → confirm [No] / [Yes] ⟳ CM-05
- drawer [Structural Element] [Use Ontology Fragment Editor] [Class / Property / Class or Data Type picker] [chips ×] [Ontology Class Path] [Ontology Property Path] [XPath Condition] [Min/Max XSD Version] [packages] [Save] ⟳ CM-05

## CM-06 In review

- CM-06 tabs → CM-01 / CM-05 / CM-06
- CM-06 [Structural Element] [rows per page] [pages] ⟳ (reloads rules of one element)
- CM-06 card [Status] ⟳ rule (immediate save)
- CM-06 card [Editorial Notes] / [Feedback Notes] / [Mappings Notes] → notes dialog [Add new Note] [Add] ⟳ rule (500 for notes without author, FIND-118)
- CM-06 card [Query] → SPARQL query dialog

## CM-07 Groups

- CM-07 [App] → HOME-01
- CM-07 [Search by project title] [chip ×] [5 sort headers] [pagination] ⟳ client-side, empty list

## CM-08 Generate CM assertions queries

- CM-08 [App] → HOME-01; [Conceptual Mapping Rules] → CM-01
- CM-08 [Cleanup] (no effect) [Run] ⚙ → task "Generate CM assertions queries" (TSK) — replaces the `cm_assertions` SPARQL suite content (SPQ area)

## Connections leaving the area

- CM-01 SHACL dialog ⚙ → TSK (task list), result in SHC (SHACL test suites)
- CM-01 RML dialog [Update content] ⟳ writes a generic triple map fragment (TM area)
- CM-01 / CM-02 / CM-03 / CM-05 packages ⟳ change package membership (PKG)
- CM-08 [Run] ⚙ → TSK; rewrites SPQ suite `cm_assertions`

## Reachability

Every CM place is reachable from the shell or another CM place except CM-07 (no inbound link) and
CM-08/CM-02/CM-03/CM-04, which are reached only from CM-01 (CM-03 also from itself via Clone).
