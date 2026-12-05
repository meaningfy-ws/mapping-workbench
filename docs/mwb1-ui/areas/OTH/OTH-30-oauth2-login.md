# OTH-30 OAuth2 login (next-auth experiment, crashes)

| | |
|---|---|
| Route | `/auth/oauth2/login` |
| Reached from | nothing; no `paths.js` entry — URL only |
| Roles | anyone (its guards are commented out), captured logged out (`--anon`) |
| Source | `mapping_workbench/frontend/src/pages/auth/oauth2/login.js:13@6cb1672c`; `SessionProvider` commented out at `mapping_workbench/frontend/src/pages/_app.js:35@6cb1672c` |
| Images | `img/OTH-30.png` |
| Capture | `captures/OTH-30.json` |

![OTH-30](../../img/OTH-30.png)

## Works? What it shows

No. The page calls next-auth's `useSession()`, but the app does not wrap pages in next-auth's
`SessionProvider`, so it throws "[next-auth]: `useSession` must be wrapped in a <SessionProvider />"
(2 page errors; dev overlay). No API calls.

What it would do: a bare "sign in with gooogle" button (`signIn('google')` via next-auth), or "sign
out" when signed in. An abandoned alternative to the backend Google OAuth flow that SHELL-02.E07 and
SHELL-09 use.

## Active elements

None of the page's own; the node is the help-desk iframe (as SHELL-01.E43).

| id | region | kind | label | does | API call | leads to |
|---|---|---|---|---|---|---|
| OTH-30.E01 | floating | iframe | (help "?") | help-desk widget (as SHELL-01.E43) | external | — |

Check: 1 interactive nodes = 1 page + 0 shell. (The crash removes the settings button; `/auth/*`
pages have no app layout.)

## States

| State | Image | What it shows |
|---|---|---|
| default | `img/OTH-30.png` | Next.js "Unhandled Runtime Error" overlay, `useSession` error |

## Observations

- Half-built experiment, crashes (finding: dead-end). No requirement.
