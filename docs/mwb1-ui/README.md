# MWB1 UI inventory

Screens, active elements, breadboards and derived requirements of Mapping Workbench 1, read from
the running application (`develop` @ `6cb1672c`) with real data. The plan and its progress:
[PLAN.md](PLAN.md). The screen catalogue: [index.md](index.md). Findings: [findings.md](findings.md).

## Where this belongs

Tracked by the OpenSpec change **`mwb1-ui-inventory`** in `mapping-workbench-v2`
(`openspec/changes/mwb1-ui-inventory/`: EPIC, PLAN, open tasks), shaped after the fact on
2026-12-05, child of `mwb2-mvp-roadmap`.

This inventory is input to the MWB2 MVP EPIC (`mapping-workbench-v2`,
`openspec/changes/mwb2-mvp-roadmap/`), which compares MWB1 with MWB2 (its
`analysis/matrix-screens.md` scores the Figma screens; this inventory adds the screens as built and
run). It lives here, next to the code it describes, until it is moved. To move it: copy
`docs/mwb1-ui/` to `docs/research/mwb1/sources/app/` in MWB2 (the corpus layout of
`docs/research/mwb1/README.md`, where `sources/code/frontend-screens.md` is the static reading this
run complements), keep the ids, and cite code as `<path>:<line>@6cb1672c` as both corpora already do.
No comparison with MWB2 is made here.

## Layout

```
PLAN.md            phases, checks, progress
index.md           screen catalogue (one row per screen)
areas/<AREA>/<ID>-<slug>.md   one page per screen
img/<ID>[-<state>].png        screenshots
breadboards/<AREA>.md         places, affordances, connections; navigation.md for the shell
requirements/<AREA>.md        derived requirements
findings.md        bugs, dead ends, half-built screens
tools/             capture tool
```

## Ids

- **Area codes**, in menu order: `HOME` home, `SHELL` layout and auth, `PRJ` projects, `TDS` test
  data suites, `ONT` ontology files, terms and namespaces, `FN` fields and nodes, `CM` conceptual
  mapping rules, `TM` triple maps, `VMR` value mapping resources, `SPQ` SPARQL test suites, `SHC`
  SHACL test suites, `PKG` mapping packages and their states/reports, `TSK` tasks, `ADM` users,
  customers, settings, `OTH` pages not reachable from the menu.
- **Screen**: `<AREA>-nn`, e.g. `CM-03`. A screen is a route; a state of a screen (tab, dialog,
  empty) is `<AREA>-nn/<state>`, image `img/<AREA>-nn-<state>.png`.
- **Element**: `<AREA>-nn.Enn`, numbered top-left to bottom-right per region.
- **Requirement**: `REQ-<AREA>-nnn`. **Finding**: `FIND-nnn`.

Ids are never reused; a removed item keeps its id with the note `withdrawn`.

## Screen page template

```markdown
# <ID> <Title>

| | |
|---|---|
| Route | `/app/...` (params) |
| Reached from | <element ids / menu> |
| Roles | all / admin |
| Source | `mapping_workbench/frontend/src/...:line@6cb1672c` |
| Images | `img/<ID>.png`, ... |

## Purpose
What the user comes here to do, in one or two sentences.

## Regions
Named areas of the screen, top to bottom.

## Active elements
| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|

## States
default / empty / loading / error / dialogs and tabs, each with its image.

## Observations
Behaviour worth knowing, linked to findings (FIND-nnn).
```

## Local stack

| Part | How it runs | Address |
|---|---|---|
| MongoDB 5.0.10 | Docker container `mwb1-local-mongo`, volume `mwb1-local-mongo-data` | `localhost:27017`, db `mapping_workbench_local` |
| Backend | `venv/bin/uvicorn mapping_workbench.backend.core.entrypoints.api.main:app --host 127.0.0.1 --port 8000` (Python 3.10 venv, plus `setuptools<80` for pyshacl) | <http://localhost:8000/api/v1/docs> |
| Frontend | `npm run dev` in `mapping_workbench/frontend` | <http://localhost:3000> |

Run the backend and frontend as user services, outside any agent session:
`systemd-run --user --unit=mwb1-backend …` and `--unit=mwb1-frontend …`; stop them with
`systemctl --user stop mwb1-backend mwb1-frontend`. A processing run takes ~35 min, and the end
of an agent session stops everything it started, `setsid nohup` included, which loses the run
(2026-12-05: run 2 at 15:58, run 5 at 19:56).

Login `admin@example.com` / `admin` (local only). Configuration: `.env` at the repository root and
`.env` in `mapping_workbench/frontend/`, both ignored by git.
