# Requirements: SHELL

Derived from SHELL-01 … SHELL-08 as built.

| id | requirement | trace |
|---|---|---|
| REQ-SHELL-001 | Every application page shall require a signed-in user; an anonymous visit shall go to the login page and return to the requested page after login. | SHELL-02 redirect; `mapping_workbench/frontend/src/guards/auth-guard.js:24@6cb1672c` |
| REQ-SHELL-002 | Users shall sign in with email and password (email valid, both required, ≤ 255 characters), optionally "remembered" for 24 hours, or with a Google account. | SHELL-02.E03–E07 |
| REQ-SHELL-003 | A visitor shall be able to register with a name, an email (the login), a password of 7–255 characters and an acceptance of terms. | SHELL-03.E02–E07 |
| REQ-SHELL-004 | A user shall work in one selected project at a time (the session project); the selection shall be stored on the server per user and shall persist across sessions. | SHELL-01.E12, E22; `POST /users/set_project_for_current_user_session` |
| REQ-SHELL-005 | The project selector shall list the user's projects, filter them by title, and offer creating a project; administrators shall also reach the project list. | SHELL-01.E21–E24 |
| REQ-SHELL-006 | The application shall show the mapping lifecycle as six ordered stages (Source & Target, Elements Definition, Conceptual Mappings, Technical Mappings, Quality Control, Mapping Packages), highlight the stage of the current page, and let the user jump to any stage; this navigation shall appear only when a project is selected. | SHELL-01.E05–E10; `arrow-buttons.js:35@6cb1672c`; `top-nav.js:84@6cb1672c` |
| REQ-SHELL-007 | A main menu shall give access to the dashboard, the six stages and the process monitor (background tasks). | SHELL-01.E13–E20 |
| REQ-SHELL-008 | The account menu shall show the signed-in user and offer project setup (for the selected project), sign-out, and, for administrators only, authorization (user management) and demo configuration. | SHELL-01.E25–E30 |
| REQ-SHELL-009 | Display preferences (primary colour, light/dark, navigation colour, vertical/horizontal layout, compact/wide content, contrast, text direction) shall be settable and reset by the user and stored on the server per user. | SHELL-01.E33–E42 |
| REQ-SHELL-010 | The user shall be able to choose the interface language (English, German, Spanish) and the time zone used to display times. | SHELL-01.E31, E32 (FIND-012, FIND-013 on how far this works) |
| REQ-SHELL-011 | The layout shall adapt to the window: a permanent icon rail from 1500 px, a drawer below. | SHELL-01 layouts; `vertical-layout.js:47@6cb1672c` |
| REQ-SHELL-012 | The application shall show its version. | SHELL-01 version label; `GET /app/settings` (API-UNTAGGED-02) |
| REQ-SHELL-013 | Help shall be available from every page through an external help-desk widget. | SHELL-01.E43; `pages/_document.js:90@6cb1672c` |
| REQ-SHELL-014 | Unknown routes and error conditions shall show a page with a way back home. | SHELL-04 … SHELL-08 |

Not derived (built but judged template leftovers): notifications bell (FIND-009).
