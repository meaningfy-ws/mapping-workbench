# TSK-01 Activities (process monitor)

| | |
|---|---|
| Route | `/app/tasks` |
| Reached from | SHELL-01.E20 "Process Monitor" (side menu) |
| Roles | any logged-in, verified user |
| Source | `mapping_workbench/frontend/src/pages/app/tasks/index.js:27@6cb1672c`, table `mapping_workbench/frontend/src/sections/app/tasks/list-table.js:36@6cb1672c`, progress `mapping_workbench/frontend/src/sections/app/tasks/task-actions.js:70@6cb1672c`; backend `mapping_workbench/backend/task_manager/adapters/task_manager.py:60@6cb1672c` |
| Images | `img/TSK-01.png`, `img/TSK-01-expanded.png`, `img/TSK-01-warnings.png`, `img/TSK-01-progress-popover.png`, `img/TSK-01-actions.png` |
| Capture | [`captures/TSK-01.json`](../../captures/TSK-01.json) |

![TSK-01](../../img/TSK-01.png)

## Purpose

Follow the background tasks the server runs — imports, package processing, transformations, term
discovery, project cleanup — see whether they finished or failed and why, and cancel or remove them.

## What a task is

Long operations are started through the API and run in a process pool of the backend (10 workers,
`MW_TASK_MANAGER_MAX_WORKERS`; timeout 7200 s, `MW_TASK_TIMEOUT`). The task list is held **in the
memory of the backend process** (`task_manager.py:79`, `self.tasks = []`): it is not stored in
MongoDB, it is lost when the backend restarts, and it is the same list for every user and every
project. Each task has a name, status (QUEUED, RUNNING, FINISHED, TIMEOUT, FAILED, CANCELED), the
creating user, created/started/finished times, an exception message, warnings, and for some tasks a
progress record (actions, each with named steps and their status).

## Regions

1. **Shell** (SHELL-01).
2. **Title** "Activities", breadcrumb App › Activities.
3. **Toolbar**: search box, Refresh, Delete All Tasks.
4. **Table**: chevron (only for tasks with an error message or warnings), Title, Created At, Start
   Time, Started By, Finished At, Duration, Status (pill plus a progress bar of steps), row menu.
5. **Pagination**.

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| TSK-01.E01 | title | link | App | navigate | — | HOME-01 |
| TSK-01.E02 | toolbar | icon button + text input | (search) "Search" | filters the loaded list (task name, times, status), client side | — | — |
| TSK-01.E03 | toolbar | button `#refresh_button` | Refresh | reloads the list (the page does not refresh by itself) | `GET /task_manager` | — |
| TSK-01.E04 | toolbar | button `#delete_all_button` | Delete All Tasks | **no confirmation**: removes every task of every user from the list, running ones included | `DELETE /task_manager/delete_all` (`index.js:53`) | — |
| TSK-01.E05a | table head | sort header | Title | sorts the loaded list | — | — |
| TSK-01.E05b | table head | sort header | Created At | sorts the loaded list; default sort, descending | — | — |
| TSK-01.E05c | table head | sort header | Start Time | sorts on a misspelt field and does nothing (finding) | — | — |
| TSK-01.E05d | table head | sort header | Finished At | sorts the loaded list | — | — |
| TSK-01.E05e | table head | sort header | Status | sorts the loaded list | — | — |
| TSK-01.E06 | row | icon button | (chevron) | only on tasks with an exception or warnings: expands "Message" (the exception text) and/or "Warnings" grouped by type with counts | — | `img/TSK-01-expanded.png`, `img/TSK-01-warnings.png` |
| TSK-01.E07 | row | hover area | (status pill and step bar) | on hover, for tasks with progress: a popover listing each action and its steps, coloured by step status (green finished, orange running, red failed, grey queued) | — | `img/TSK-01-progress-popover.png` |
| TSK-01.E08 | row | icon button `#actions-menu-button` | ⋯ | opens the row menu | — | menu |
| TSK-01.E09 | row menu | menu item `#cancel_button` | Cancel | only for QUEUED or RUNNING tasks; cancels without confirmation | `POST /task_manager/cancel/{task_id}` | — |
| TSK-01.E10 | row menu | menu item `#delete_button` | Delete | removes the task from the list, without confirmation | `DELETE /task_manager/delete/{task_id}` | — |
| TSK-01.E11 | pagination | select + icon buttons | rows per page; first / previous / page / next / last | client-side paging | — | — |

Check: 52 interactive nodes = 24 page + 28 shell.

Detail (phase 3): the default capture lists 52 interactive nodes: 24 page nodes — E01, E02 (2), E03,
E04, the table scroll region (1), E05 (5 sortable headers), E06 (3 rows with a chevron), E08 (4
rows), E11 (6) — all matched; 28 shell nodes (SHELL-01). The row menu of a finished task shows only
Delete (`captures/TSK-01-actions.json`).

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/TSK-01.png` | 4 tasks: two "Terms Discovery Task" (finished; failed), "Processing Package package_eforms_sdk1.13_epo4.0 Task" (failed after 31:54), "Importing eForms SDK versions: 1.13.3" (finished) |
| expanded | `img/TSK-01-expanded.png` | the failed package-processing task: Message "Task <Task pending …> got Future <Future pending …> attached to a different loop" — a Python asyncio error shown raw |
| warnings | `img/TSK-01-warnings.png` | the SDK import task: Warnings 1 — type "SDKs imported from remote repository (not found in the pool)", message "1.13.3 eForms SDK imported from remote" |
| progress-popover | `img/TSK-01-progress-popover.png` | "Process Package": steps create_package_state … validate_package_sparql green, save_package_state orange; the status pill says FAILED while the popover icon is a red cross |
| actions | `img/TSK-01-actions.png` | row menu of a finished task: Delete only |
| running | `img/TSK-01-running.png` | run 5 in progress (19:19): status RUNNING with a step bar (1 step green, 1 orange, the rest grey); Finished At and Duration "-". The list holds this one task only: the backend was restarted before it, and the task list lives in memory, so every earlier task is gone (FIND-149). Created 19:13:56, started 19:17:24: the task waited 3.5 min in the queue with no other task running |

No task was cancelled or deleted. Empty state not reachable without deleting tasks.

## Observations

- At capture time (14:50) the package-processing run that the brief described as running had
  already **FAILED** at 14:37:31 with an asyncio "attached to a different loop" error at its last
  step, save_package_state (`img/TSK-01-expanded.png`) — for the lead/PKG area (finding).
- Delete All Tasks, Delete and Cancel act at once with no confirmation, and Delete All removes other
  users' tasks too (finding).
- The list does not poll: a running task's status only changes on Refresh.
- Start Time is empty ("-") for several finished tasks, so Duration is "-" too: the start time is
  not recorded for every kind of task.
- "Started By" shows `admin@mw.local` for tasks of the earlier admin account (see FIND-005).
- The menu says "Process Monitor", the page says "Activities", the API says tasks: three names.
- Exception messages are raw Python text; warnings are shown as plain strings.
- The sort header for Status uses `task_status` while the search column list uses `status`
  (`index.js:25`), a field tasks do not have, so search does not match the status text; and Start Time sorts on
  `stated_at` (`list-table.js:121`), a field that does not exist.
