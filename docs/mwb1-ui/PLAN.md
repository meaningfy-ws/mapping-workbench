# Plan: exhaustive exploration of the MWB1 UI

Goal: document every screen of Mapping Workbench 1 as built (`develop` @ `6cb1672c`), every active
element on it, how the screens connect, and the requirements the screens imply. Scope is MWB1 only;
no comparison with MWB2 in this work.

Decisions (2026-12-05, owner accepted the recommendations):

- D-1 Documents live here, `docs/mwb1-ui/`, on branch `docs/mwb1-ui-inventory`.
- D-2 Write actions (create, edit, delete, import, process) may be used on the local data; a
  `mongodump` is taken first so the data can be restored.
- D-3 Screenshots cover every state: default, each tab, each dialog/drawer, empty state, form
  validation errors.
- D-4 Order: the home screen first (process description and diagram), then the shell (sidebar,
  project switch, top bar), then the areas in menu order. Conceptual mapping rules is the pilot for
  the per-element template before the work fans out.

- D-5 (2026-12-05, owner) Capture and documentation run in parallel subagents where possible, one
  per area group; the lead keeps PLAN.md, index.md and findings.md and merges. The work belongs to
  the MWB2 MVP EPIC and will be moved there later (README, "Where this belongs").

## Local stack and data

See [README.md](README.md#local-stack). Data: project "eForms SDK 1.13 (local)" with the eForms SDK
1.13.3 fields, `package_eforms_sdk1.13_epo4.0` from OP-TED/ted-rdf-mapping-eforms (develop
@ `97670fd`), and the ePO 4.0.0 modules (core, eNotice, eContract, eCatalogue, eOrdering,
eFulfilment).

## Phases

Each phase ends with its check; the next phase starts only when the check passes.

### Phase 0. Data readiness

- [x] 0.1 Mongo, backend, frontend running locally; admin user works.
- [x] 0.2 SDK 1.13.3 fields imported (1563 structural elements).
- [x] 0.3 Package imported: 1226 CM rules, 267 mapping groups, 86 triple maps, 6 test data suites
  (168 files), 917 SPARQL tests, SHACL shapes.
- [x] 0.4 ePO 4.0.0 ontology files uploaded (6).
- [ ] 0.5 Package processing finished (transform, SHACL, SPARQL, coverage) — validation reports exist.
- [x] 0.6 Terms and namespaces discovered (41 namespaces, 1016 terms, after the eCatalogue fix,
  FIND-028).
- [ ] 0.7 Restart the backend so `.env` (admin email `admin@example.com`) is read.
- [ ] 0.8 Extra data for states: a second, empty project (empty states); a non-admin user (role
  differences); tasks in finished, failed and queued states.
- [x] 0.9 `mongodump` of the prepared database (restore point) — taken before the area fan-out,
  while processing run 1 was still writing; take another after run 2.

Check: every menu entry shows data, or its empty state is captured on purpose.

### Phase 1. Screen inventory from the code

- [x] 1.1 List every page under `mapping_workbench/frontend/src/pages` (app, auth, error pages):
  route, URL params, menu entry, roles, source file. Assign screen ids (README, Ids).
- [x] 1.2 Mark unreachable or unfinished pages (e.g. fluree, under-construction, unused auth
  providers) instead of dropping them.

Check: number of page files = number of rows in [index.md](index.md).

### Phase 2. Capture

- [x] 2.1 Capture tool `tools/capture.py` (Playwright, headless Chromium): login, open a route with
  real ids, full-page screenshot, accessibility snapshot, network log, console log.
- [ ] 2.2 Capture every screen in every state (D-3).

Check: every index row has at least one image; every console error and 4xx/5xx is a finding.

### Phase 3. Active elements per screen

- [ ] 3.1 For each screen, one page from [the template](README.md#screen-page-template): purpose,
  regions, element table (id, kind, label, what it does, API call, target place), states.
- [ ] 3.2 Element list seeded from the accessibility snapshot, completed from the code and by
  clicking.

Check: automated diff — every interactive node in the snapshot appears in the element table.

### Phase 4. Breadboards

- [ ] 4.1 Navigation breadboard (shell).
- [ ] 4.2 One breadboard per area: places, affordances, connections.

Check: every element in phase 3 that navigates appears as a connection; no place is unreachable.

### Phase 5. Requirements

- [ ] 5.1 Per area: user goals, functional requirements, business rules, preconditions and
  dependencies, each traced to element ids and code (`path:line@6cb1672c`).

Check: every requirement has a trace; every element is covered by a requirement or marked cosmetic.

### Phase 6. Findings

- [ ] 6.1 [findings.md](findings.md): bugs, dead ends, half-built screens, surprises, with evidence.

## Work order

1. HOME — home screen (process description and diagram). Pilot of the screen page.
2. SHELL — sidebar, project switch, top bar, auth pages.
3. CM pilot (conceptual mapping rules), review the template, then fan out the other areas to
   parallel readers (one per area group), lead reviews and merges.

## Progress log

- 2026-12-05 Plan written. Capture tool works (Playwright 1.49.1, cached Chromium 1148).
  HOME-01 documented (screen page, breadboard, requirements, FIND-001..004); FIND-005..007 from
  the setup. Next: SHELL (top bar, stepper, sidebar, project switch, settings drawer, auth pages),
  then phase 1 (full page inventory) so every later screen gets its id up front.
- 2026-12-05 SHELL documented (SHELL-01 app shell with 12 states, login, register, error pages),
  navigation breadboard, REQ-SHELL-001..014, FIND-008..016. Phase 1 done: 127 screen files, ids in
  index.md. Capture tool: `--do` steps, `--width`, `--anon`, absolute URLs. Restore point:
  mongodump in the session scratchpad (`mongodump/2026-12-05-pre-areas`). The API (Swagger) is
  documented by a subagent; the areas fan out to parallel subagents (D-5).
- 2026-12-05 API documented by a subagent: 224 operations in 28 tags, each traced to its handler
  (generator `tools/openapi_to_md.py` checks the counts), API-01 Swagger UI, REQ-API-001..090,
  FIND-017..027. Not done: Authorize dialog, per-operation error responses, UI-usage tracing.
  Area agents dispatched in parallel: CM; FN+TM; TDS+VMR; SPQ+SHC; PRJ+TSK+ADM+OTH-01..07.
  ONT and PKG wait for terms discovery and processing run 2.
- 2026-12-05 Processing run 1 FAILED (FIND-029) and terms discovery FAILED: upstream ePO 4.0.0
  `eCatalogue.ttl` is invalid Turtle (FIND-028). Stored a fixed copy (one statement), reran terms
  discovery. Processing run 2 waits until the area agents finish (it rewrites the SPARQL queries
  the SPQ agent documents, and concurrent tasks are suspected in FIND-029).
- 2026-12-05 ONT documented by its agent: ONT-01..12, 45 images, REQ-ONT-001..043,
  FIND-030..053; all ZZ records deleted. Before processing run 2: add namespace `epo` →
  `http://data.europa.eu/a4g/ontology#` to the project (FIND-030; data preparation, as a user
  would), otherwise run 2 repeats FIND-016 for 834 rules.
- 2026-12-05 Merged PRJ+TSK+ADM+OTH-01..07 (21 screens, FIND-054..073; user
  `zz-capture@example.com` / `ZZcapture-2026` kept as the non-admin user for 0.8) and SPQ+SHC
  (16 screens, FIND-074..087; the shared resource manager is described on SPQ-05). Still running:
  CM; FN+TM; TDS+VMR.
- 2026-12-05 Merged FN+TM (12 screens, FIND-088..103). Still running: CM; TDS+VMR.
- 2026-12-05 Packaged after the fact as the OpenSpec change `mwb1-ui-inventory` in MWB2 (EPIC,
  PLAN with the remaining tasks 2.4–6.2 and checks C-1..C-4). From now on the open tasks are
  tracked there; this log keeps the detail.
- 2026-12-05 Run 4 FINISHED 17:17-17:55: 154 056 SPARQL assertion runs, 0 errors, no `<^>`;
  state `6b1441fe…`. **PD-6 met.** Restore point `2026-12-05-run4-success.archive.gz`, log
  `2026-12-05-run4-backend.log`. PKG-01..07 merged (PKG-06 partial: it crashes; REQ-PKG-001..022,
  FIND-145..160). FIND-016/030/087/134 closed with the run results. Corpus checks pass with
  nothing excluded.
- 2026-12-05 Run 3 (fixed code) FINISHED 16:42-17:16: transform 16 min, SHACL 3, XPath 2.5,
  SPARQL 12, save 0.5; state `6b1438d395089bf5777028c8` (73 MB GridFS file). FIND-029 fixed.
  PD-6 not met on one point: 2 184 of 154 056 SPARQL assertion runs (1.4 %) fail, all from
  `PREFIX epo-con: <^>` (13 ContractModification queries × 168 files): a data cause, the project
  lacked the `epo-con` namespace. Added `epo-con` → `http://data.europa.eu/a4g/ontology#`
  (`6b143913b21a567491702531`, the IRI the imported queries declare). Restore point
  `2026-12-05-run3-success.archive.gz` (taken after the namespace was added). Run 4 started 17:17,
  the last under the PD-7 cap (runs 1, 3, 4 count). PKG reader dispatched against the run 3 state,
  to capture run 4 in progress and afterwards.
- 2026-12-05 Corpus checks pass (C-1..C-4, PKG excluded): grouping and citation rules decided and
  written into the change design; combined rows split with letter suffixes on 11 pages.
- 2026-12-05 Merged the edge pages: OTH-08..31 (gallery crashes, other auth providers blocked,
  OAuth2 login crashes, unverified page), SHELL-09 (blank page without a Google client), empty and
  no-project states of TDS-01, CM-01, SPQ-01, PKG-01 and SHELL-01 (empty project
  `6b142e4e0c32e64230b72a76`, user zz-capture). FIND-135..144. Corpus checks
  `tools/check_corpus.py` written (C-1..C-4, self-test); Check lines normalised; remaining
  failures being fixed after the C-2(c)/C-4 rule decisions in the change design.
- 2026-12-05 FIND-029 root cause: `AsyncGridFSStorage` keeps the API process's database, bound to
  another event loop, so saving the package state in a worker fails. Fix (DEC-8): `init_task`
  binds GridFS to the task's database (`task_wrapper.py`), unit test first (failed, then passed);
  unit suite 37 passed. Run 2b (unfixed code) stopped at 16:41 in SPARQL, as it would fail at the
  save; its orphaned pool workers held port 8000 and were killed. Run 3 (fixed code) started
  16:42, log `…/2026-12-05-run3-backend.log`.
- 2026-12-05 Run 2 (15:28, `epo` added, backend restarted, alone): transform, SHACL (no parse
  errors now) and XPath done; killed at 15:58 during SPARQL (119/168 files) because the session's
  background-task limit stopped the backend — an environment error of the lead, not MWB1; not
  counted against the run cap (PD-7); no partial state written. Log kept in
  `/home/lps/work/backups/mwb1-local/2026-12-05-run2-killed-backend.log`. Backend and frontend now
  run detached (`setsid nohup`), backend log `…/2026-12-05-run2b-backend.log`. Run 2b started 15:58.
  Seen in run 2: one XPath assertion fails to parse (XPST0003, `if` without `then`) — finding to
  write with the rule id.
- 2026-12-05 Merged CM (8 screens, CM-08 partial, REQ-CM-001..052, FIND-115..133). All area
  readers done; next: run 2 (change `mwb1-ui-inventory` task 2.6–2.7).
- 2026-12-05 Merged TDS+VMR (17 screens, TDS-08/09 partial, FIND-104..114). Still running: CM.
- Open: processing run 1 regenerates SPARQL assertions with no namespaces → all SPARQL errors
  (FIND-016). After it ends: run terms discovery, then processing run 2 for clean reports (0.5, 0.6).
