# Breadboard: navigation (SHELL)

Places are screens; affordances in `[brackets]`; `→` is a connection. Every `/app/**` place carries
the shell affordances below; they are listed once here and not repeated per area.

## Entry

- (any `/app/**`, no session) → SHELL-02 Log in `?returnTo=<path>`
- SHELL-02 [Log In] → `returnTo` or `/app` (HOME-01)
- SHELL-02 [Register] → SHELL-03
- SHELL-02 [Sign in with Google] → Google → `/auth/callback/google` → `/app`
- SHELL-03 [Register] → `returnTo` or `/app` (HOME-01)
- SHELL-03 [Log in] → SHELL-02

## Shell (on every app page)

- [logo] / [Dashboard] → HOME-01
- [Source & Target] (menu and stepper) → `/app/test-data-suites`
- [Elements Definition] menu → `/app/fields-and-nodes/develop`; stepper → `/app/fields-and-nodes/overview` (FIND-008)
- [Conceptual Mappings] menu → `/app/conceptual-mapping-rules/develop`; stepper → `/app/conceptual-mapping-rules/overview` (FIND-008)
- [Technical Mappings] → `/app/triple-map-fragments`
- [Quality Control] → `/app/sparql-test-suites`
- [Mapping Packages] → `/app/mapping-packages`
- [Process Monitor] → `/app/tasks`
- [project switch] → project menu
  - [project row] → (session project set) → HOME-01
  - [Create Project] → `/app/projects/create`
  - [View Projects] (admin) → `/app/projects`
- [account] → account menu
  - [Profile] → disabled
  - [Project Setup] (project selected) → `/app/projects/<id>/edit`
  - [Authorization] (admin) → `/app/authorization`
  - [Demo Config] (admin) → `/app/demo-config`
  - [Logout] → SHELL-02
- [time zone], [language], [settings] → same page, changed display
- [help ?] → external help-desk widget

## Error pages

- SHELL-04 … SHELL-08 [Back to Home] → HOME-01

## Unreachable from the shell

Reached only by typing the URL or from within pages (to be confirmed per area): `/app/fields-tree`,
`/app/fluree`, `/app/fluree-crypt`, `/app/customers/**`, `/app/account`, the template auth pages
(`/auth/amplify/**`, `/auth/auth0/**`, `/auth/firebase/**`, `/auth/oauth2/login`, `/auth/unverified`),
and the template component gallery `/components/**`.
