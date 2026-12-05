# SHELL-01 App shell (layout around every `/app` page)

| | |
|---|---|
| Route | every page that uses the app layout: `/`, `/app/**` (shown here on `/app`) |
| Reached from | after login; it frames every screen |
| Roles | any logged-in user; some menu entries admin-only (see elements) |
| Source | `mapping_workbench/frontend/src/layouts/app/layout.js:10@6cb1672c` (auth guard, layout choice), `layouts/app/vertical-layout/vertical-layout.js:47@6cb1672c`, `layouts/app/vertical-layout/top-nav.js:1@6cb1672c`, `layouts/app/vertical-layout/side-nav.js:1@6cb1672c`, `layouts/app/config.js:19@6cb1672c` (menu), `sections/components/arrow-buttons/arrow-buttons.js:35@6cb1672c` (stepper), `layouts/app/project-switch2/project-switch.js:36@6cb1672c`, `layouts/app/account-button/account-popover.js:25@6cb1672c`, `layouts/app/time-switch/time-switch.js:1@6cb1672c`, `layouts/app/language-switch/language-popover.js:1@6cb1672c`, `components/settings/settings-drawer/settings-drawer.js:22@6cb1672c`, `pages/_app.js:114@6cb1672c`, `pages/_document.js:90@6cb1672c` (help-desk widget) |
| Images | see States |

![SHELL-01](../../img/SHELL-01.png)

## Purpose

The frame around every working page: it shows where the user is in the mapping lifecycle, lets
them switch project, move between the lifecycle stages, and reach account, project setup, admin
pages, display settings and help.

## Layouts

The shell has three arrangements, chosen by window width and a per-user setting:

| Arrangement | When | Navigation | Image |
|---|---|---|---|
| Vertical, wide | layout = vertical (default) and width ≥ 1500 px | icon-only side rail (88 px), labels as tooltips; top bar; stepper | `img/SHELL-01.png`, `img/SHELL-01-sidenav-tooltip.png` |
| Vertical, drawer | layout = vertical and width < 1500 px | side rail hidden; the menu button opens a drawer with labels and the project switch | `img/SHELL-01-drawer.png` |
| Horizontal | layout = horizontal (settings drawer) | top bar with logo, notifications bell; a second bar with project switch and the menu as labelled tabs; stepper below | `img/SHELL-01-horizontal.png` |

Breakpoint: `vertical-layout.js:47` (`BREAK_POINT = 1500`).

## Regions (vertical, wide)

1. **Side rail** (left): logo, project switch, menu (8 entries), help button, version label ("local" = `MW_APP_VERSION`, from `GET /app/settings`).
2. **Top bar**: menu button, title "Mapping Process", time zone, language, account.
3. **Stepper** (under the top bar): six lifecycle stages as arrow buttons. Shown only when a project is selected (`top-nav.js:84`). The stage matching the current route is highlighted.
4. **Content** (the page).
5. **Floating**: settings button (bottom right), help-desk button "?" (bottom left; Atlassian JSD widget).

## Menu (side rail / drawer) and stepper

Two navigation controls point to the lifecycle stages. They do not agree on targets:

| Stage | Side menu → route (`config.js`) | Stepper → route (`arrow-buttons.js`) | Stepper highlighted on routes containing |
|---|---|---|---|
| Dashboard | `/` | — | — |
| Source & Target | `/app/test-data-suites` | `/app/test-data-suites` | ontology-terms, ontology-files, namespaces, test-data-suites |
| Elements Definition | `/app/fields-and-nodes/develop` | `/app/fields-and-nodes/overview` | fields-and-nodes |
| Conceptual Mappings | `/app/conceptual-mapping-rules/develop` | `/app/conceptual-mapping-rules/overview` | conceptual-mapping-rules |
| Technical Mappings | `/app/triple-map-fragments` | `/app/triple-map-fragments` | triple-map-fragments, value-mapping-resources |
| Quality Control | `/app/sparql-test-suites` | `/app/sparql-test-suites` | sparql-test-suites, shacl-test-suites |
| Mapping Packages | `/app/mapping-packages` | `/app/mapping-packages` | mapping-packages |
| Process Monitor | `/app/tasks` | — | — |

Routes that light up no stage: `/app/projects/**`, `/app/tasks/**`, `/app/users/**`, `/app/fields-tree`, `/app/authorization`, `/app/demo-config`. (FIND-008)

## Active elements

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| SHELL-01.E01 | top bar | icon button `#open_sidebar` | (menu) | opens the drawer (below 1500 px); no visible effect in the wide layout | — | drawer |
| SHELL-01.E02 | top bar | button | UTC +1 (current) | opens the time-zone menu (E31); disabled when the browser's offset is UTC+2 | — | menu |
| SHELL-01.E03 | top bar | icon button | (flag) "Language" | opens the language menu (E32) | — | menu |
| SHELL-01.E04 | top bar | icon button `#account_button` | (avatar) | opens the account menu (E25–E30) | — | menu |
| SHELL-01.E05 | stepper | arrow link | Source & Target | navigate | — | `/app/test-data-suites` |
| SHELL-01.E06 | stepper | arrow link | Elements Definition | navigate | — | `/app/fields-and-nodes/overview` |
| SHELL-01.E07 | stepper | arrow link | Conceptual Mappings | navigate | — | `/app/conceptual-mapping-rules/overview` |
| SHELL-01.E08 | stepper | arrow link | Technical Mappings | navigate | — | `/app/triple-map-fragments` |
| SHELL-01.E09 | stepper | arrow link | Quality Control | navigate | — | `/app/sparql-test-suites` |
| SHELL-01.E10 | stepper | arrow link | Mapping Packages | navigate | — | `/app/mapping-packages` |
| SHELL-01.E11 | side rail | link | (logo) | navigate home | — | `/` |
| SHELL-01.E12 | side rail | box `#project_switch` | (project colour dot; title in drawer/tooltip) | opens the project menu (E21–E24) | — | menu |
| SHELL-01.E13 | side rail | link | Dashboard | navigate | — | `/` |
| SHELL-01.E14 | side rail | link | Source & Target | navigate | — | `/app/test-data-suites` |
| SHELL-01.E15 | side rail | link | Elements Definition | navigate | — | `/app/fields-and-nodes/develop` |
| SHELL-01.E16 | side rail | link | Conceptual Mappings | navigate | — | `/app/conceptual-mapping-rules/develop` |
| SHELL-01.E17 | side rail | link | Technical Mappings | navigate | — | `/app/triple-map-fragments` |
| SHELL-01.E18 | side rail | link | Quality Control | navigate | — | `/app/sparql-test-suites` |
| SHELL-01.E19 | side rail | link | Mapping Packages | navigate | — | `/app/mapping-packages` |
| SHELL-01.E20 | side rail | link | Process Monitor | navigate | — | `/app/tasks` |
| SHELL-01.E21 | project menu | text input | Search project | filters the project list by title (client side, case-insensitive) | — | — |
| SHELL-01.E22 | project menu | menu item (per project) | project title | selects the project for the session, then reloads on `/` | `POST /users/set_project_for_current_user_session` | `/` |
| SHELL-01.E23 | project menu | link `#create_project_button` | Create Project | navigate | — | `/app/projects/create` |
| SHELL-01.E24 | project menu | link `#go_projects_button` | View Projects (admin only) | navigate | — | `/app/projects` |
| SHELL-01.E25 | account menu | text | (user email) | — | — | — |
| SHELL-01.E26 | account menu | link, **disabled** | Profile | — (always disabled) | — | (`/app/account`) |
| SHELL-01.E27 | account menu | link `#project_setup_button` | Project Setup (only when a project is selected) | navigate | — | `/app/projects/<session project>/edit` |
| SHELL-01.E28 | account menu | link `#authorization_button` | Authorization (admin only) | navigate | — | `/app/authorization` |
| SHELL-01.E29 | account menu | link `#authorization_button` (same id, FIND-010) | Demo Config (admin only) | navigate | — | `/app/demo-config` |
| SHELL-01.E30 | account menu | button | Logout | signs out, reloads → login | `POST /auth/jwt/logout` (via `authApi.signOut`) | `/auth/jwt/login` |
| SHELL-01.E31 | time-zone menu | menu items | UTC, UTC +3 | sets the display time zone (global state) | — | — |
| SHELL-01.E32 | language menu | menu items | English, German, Spanish | switches the UI language; toast "Language changed" | — | — |
| SHELL-01.E33 | floating | button "Settings" | (sliders icon) | opens App Settings drawer | — | drawer |
| SHELL-01.E34 | settings drawer | icon button | (reset; red dot when settings differ from default) | resets display settings | `POST /users/set_app_settings_for_current_user` | — |
| SHELL-01.E35 | settings drawer | icon button | (close) | closes the drawer | — | — |
| SHELL-01.E36 | settings drawer | chips | Primary colour: Yellow, Green, Blue, Indigo, Purple | sets `colorPreset` | `POST /users/set_app_settings_for_current_user` | — |
| SHELL-01.E37 | settings drawer | chips | Colour scheme: Light, Dark | sets `paletteMode` | same | — |
| SHELL-01.E38 | settings drawer | chips | Nav colour: Blend-in, Discrete, Evident | sets `navColor` | same | — |
| SHELL-01.E39 | settings drawer | clickable tiles (div, mouse only, FIND-011) | Layout: Vertical, Horizontal | sets `layout` | same | — |
| SHELL-01.E40 | settings drawer | clickable tiles (div, mouse only) | Content: Compact, Wide | sets `stretch` | same | — |
| SHELL-01.E41 | settings drawer | chips | Contrast: Normal, High | sets `contrast` | same | — |
| SHELL-01.E42 | settings drawer | chips | Direction: Left-to-right, Right-to-left | sets `direction` | same | — |
| SHELL-01.E43 | floating | button "?" (iframe "JSD widget") | (help) | opens the Atlassian Jira Service Desk help widget (external) | external `jsd-widget.atlassian.com` | — |
| SHELL-01.E44 | top bar (horizontal layout only) | icon button "Notifications" | (bell, badge 2) | opens a notifications list | — | popover (FIND-009) |

Non-interactive: title "Mapping Process", version label.

API calls on every page load (shell): `GET /users/me`, `GET /app/settings`, `GET /projects?page=0`.

Check: 47 interactive nodes = 19 page + 28 shell.

Detail (phase 3): the wide-layout capture (`captures/SHELL-01.json`) has 47 interactive nodes:
shell 28 (top bar 4, stepper 12 = 6 links + 6 inner buttons, side rail 10 incl. the scrollable
region and logo, settings 1, help iframe 1) and the 19 HOME links. Popover and drawer elements are
counted in their state captures.

## States

| State | Image | What it shows |
|---|---|---|
| default (wide) | `img/SHELL-01.png` | icon rail, top bar, stepper |
| sidenav-tooltip | `img/SHELL-01-sidenav-tooltip.png` | hovering a rail icon shows its label |
| drawer | `img/SHELL-01-drawer.png` | 1440 px: drawer opened with labels, project switch, help, version |
| project-switch | `img/SHELL-01-project-switch.png` | project menu: search, project list (selected highlighted), Create Project, View Projects |
| account | `img/SHELL-01-account.png` | account menu: email, Profile (disabled), Project Setup, Authorization, Demo Config, Logout |
| timezone | `img/SHELL-01-timezone.png` | UTC, UTC +3 |
| language | `img/SHELL-01-language.png` | English, German, Spanish |
| language-de | `img/SHELL-01-language-de.png` | after choosing German: only the flag and the toast change (FIND-012) |
| settings | `img/SHELL-01-settings.png` | App Settings drawer (upper part) |
| light | `img/SHELL-01-light.png` | light colour scheme |
| horizontal | `img/SHELL-01-horizontal.png` | horizontal layout |
| horizontal-notifications | `img/SHELL-01-horizontal-notifications.png` | template sample notifications (FIND-009) |
| no-project | `img/SHELL-01-no-project.png` | non-admin user `zz-capture@example.com` with `settings.session.project = null`, on `/app`: the side rail keeps only the logo, project switch (no colour dot) and Dashboard; the seven stage entries are hidden (`side-nav.js:232`) and there is no stepper. The home guide below still links to every stage. 28 interactive nodes (`captures/SHELL-01-no-project.json`). |
| no-project-switch | `img/SHELL-01-no-project-switch.png` | project menu for that user: search, every project in the database (the admin's "eForms SDK 1.13 (local)" too, none selected), Create Project; no View Projects (not admin). |

## Observations

- Display settings are stored per user on the server (`POST /users/set_app_settings_for_current_user`
  → `users.settings.app.settings`), so they follow the user across browsers. The session project is
  stored the same way (`users.settings.session.project`).
- Selecting a project always reloads the app on the home page, whatever page the user was on
  (`contexts/projects/projects-provider.js:49@6cb1672c`).
- The project colour dot is derived from a hash of the project id (`project-switch.js:27`), not
  chosen by the user.
- The time-zone choice offers only UTC and UTC +3, besides showing the browser's offset; when the
  browser is at UTC+2 the control is disabled (`time-switch.js:28`). (FIND-013)
- The horizontal layout adds a notifications bell that the vertical layout does not have; its
  content is static template data (FIND-009).
