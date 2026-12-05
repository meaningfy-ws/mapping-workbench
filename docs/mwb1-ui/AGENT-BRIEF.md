# Brief for area agents

You document one area of the Mapping Workbench 1 (MWB1) UI as built and running: every screen,
every state, every active element, the breadboard of the area and the requirements it implies.
Several agents work in parallel on other areas; the lead merges.

## Read first

1. [README.md](README.md) — ids, layout, screen page template, local stack.
2. [PLAN.md](PLAN.md) — phases and checks (you do phases 2–5 for your area).
3. Examples of finished pages: [HOME-01](areas/HOME/HOME-01-home.md),
   [SHELL-01](areas/SHELL/SHELL-01-app-shell.md), [SHELL-02](areas/SHELL/SHELL-02-login.md).
4. Your rows in [index.md](index.md) (ids are fixed there; do not invent new screen ids — if you find
   a screen state that is really a separate route, report it).

## Environment

- Repository `/home/lps/work/repos/mapping-workbench`, branch `docs/mwb1-ui-inventory`, code at
  commit `6cb1672c`. Frontend sources `mapping_workbench/frontend/src/` (pages, `sections/`,
  `api/`), backend `mapping_workbench/backend/`.
- UI http://localhost:3000 (Next.js dev server: the first open of a page compiles, 5–20 s).
  Backend http://127.0.0.1:8000/api/v1 (Swagger at `/api/v1/docs`).
- Login `admin@example.com` / `admin`. The admin's session project is
  **"eForms SDK 1.13 (local)"**, id `6b140a06eb687b428af7d266`. Its mapping package id is
  `6b140b89eb687b428af7d848`.
- Data: eForms SDK 1.13.3 fields (1563 structural elements), 1226 CM rules, 267 mapping groups,
  86 generic triple maps, 6 test data suites (168 files), 1 SPARQL suite (917 queries), 1 SHACL
  suite, 6 ePO 4.0.0 ontology files. Terms and namespaces are still empty; a package processing run
  is in progress (do not touch it).
- Capture tool (run from the repository root):

  ```
  uv run -q --no-project --with playwright==1.49.1 python docs/mwb1-ui/tools/capture.py \
      <ID> <route> [--state NAME] [--do STEP ...] [--width PX] [--viewport-only] [--wait MS]
  ```

  STEP: `click:<selector>`, `fill:<selector>|<value>`, `press:<key>`, `hover:<selector>`,
  `wait:<ms>`. Selectors are Playwright selectors (`text=Create`, `role=button[name="Save"]`,
  `#id`, `xpath=…`). Writes `img/<ID>[-<state>].png` and `captures/<ID>[-<state>].json` (the
  interactive elements with position, the API calls with status, console errors). Default width
  1600 (wide layout). Use `--viewport-only` for dialogs/menus; full page for the default state.
  Run several captures in parallel as background jobs followed by a plain `wait` (never pipe
  `wait` into another command).
- Real ids: `TOKEN=$(curl -s -X POST http://127.0.0.1:8000/api/v1/auth/jwt/login -d 'username=admin@example.com&password=admin' | jq -r .access_token)`
  then GET calls with `-H "Authorization: Bearer $TOKEN"`; or read Mongo:
  `docker exec mwb1-local-mongo mongo --quiet mapping_workbench_local --eval '<js>'` (read only).
- File edits: use the Write/Edit tools; shell in-place edits (`sed -i`, heredocs into files,
  inline scripts that write files) are blocked by a hook.

## Rules (shared state — read carefully)

1. **Never change the session project** (project switcher) or the **display settings** (App
   Settings drawer, language, time zone): they are stored on the server for the one admin user and
   would change every other agent's screens.
2. **Writes**: you may create records whose title/name starts with `ZZ capture` and then edit or
   delete only those. Never edit or delete imported data. For a destructive or heavy action on real
   data (delete, cleanup, import, generate, transform, process, validate), capture the screen up to
   the confirmation dialog, then cancel; describe what confirming would do from the code.
3. Do not start background tasks (package processing, transform test data, generate CM
   assertions, terms validator, imports): one is running and their results are captured later.
4. Write only your area's files: `areas/<AREA>/<ID>-<slug>.md`, `breadboards/<AREA>.md`,
   `requirements/<AREA>.md`, and `img/`, `captures/` files named with your ids. Do not edit
   `PLAN.md`, `index.md`, `findings.md`, `README.md`, `AGENT-BRIEF.md`, `tools/`, or other areas.

## What to produce per screen (the template in README.md)

- Header table: route, reached from (element ids of other screens if known, else the route that
  links here), roles, source `path:line@6cb1672c`, images, capture.
- Default image embedded. Purpose (1–2 sentences, what the user comes here to do). Regions.
- **Active elements** table: one row per interactive element of the page (shell elements excluded:
  refer to SHELL-01). For tables: column headers that sort, filters, row actions, pagination,
  bulk actions. For forms: each field with its validation (from the code: Yup schemas, required,
  max). For each element: what it does, the API call (method + path, from the capture or the code
  in `src/api/`), where it leads. Element ids `<ID>.Enn`, top-left to bottom-right per region;
  repeated row actions get one id.
- **States**: default, each tab, each dialog/drawer/menu, empty (if reachable), validation errors,
  loading/error if seen — each with its image.
- **Observations**: behaviour worth knowing; anything wrong goes to your report as a finding.
- **Check** paragraph: number of interactive nodes in the default capture, how many are page
  elements (all matched to rows) and how many are shell nodes (SHELL-01).

Per area: `breadboards/<AREA>.md` (places = screen ids, affordances in brackets, `→` connections,
including connections leaving the area) and `requirements/<AREA>.md` (`REQ-<AREA>-nnn`, what the
system shall let a user do, each traced to element ids and code).

## Report back (short, structured)

1. Screens: id → status (documented / partial + why), number of states captured.
2. Check numbers per screen (interactive nodes, matched, shell).
3. Findings for the lead to merge into findings.md: kind (bug, dead-end, half-built, surprise,
   cosmetic), where (element id), one-sentence finding, evidence (`path:line@6cb1672c`, image).
4. Records you created (title, collection) and whether you deleted them.
5. Open questions, and what you did not do.
