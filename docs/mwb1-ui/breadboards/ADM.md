# Breadboard: ADM

Places are screens (ids from [index.md](../index.md)); affordances in `[brackets]`; `→` is a
connection. API side effects in parentheses.

## Entry points

- SHELL-01 [Authorization] (admin) → ADM-04
- SHELL-01 [Demo Config] (admin) → ADM-05
- SHELL-01 [Profile] → (disabled; would be ADM-06)
- ADM-01, ADM-02, ADM-03, ADM-06: no entry point (URL only)
- SHELL-03 [Register] → `/app` (empty page, no session) — the new account appears in ADM-04
- SHELL-02 [Log In] (unverified user) → `/auth/unverified` (OTH-31)

## ADM-04 Authorization (the real user administration)

- ADM-04 [Search customers] → ADM-04 (filtered)
- ADM-04 [Name] (sort) → ADM-04
- ADM-04 [Is_Authorized] tick → ADM-04 (user activated + verified) — the user can now log in → HOME-01
- ADM-04 [Is_Authorized] untick → ADM-04 (user deactivated + unverified) — next login → `/auth/unverified`
- ADM-04 [Type] → ADM-04/role-menu → [admin] / [user] / [api] → ADM-04 (role replaced)
- ADM-04 [rows per page] / [pages] → ADM-04

## ADM-05 Demo Config

- ADM-05 [Reset Demo Data] → ADM-05 (reload; all project data dropped and demo projects re-imported
  when `DEMO_ENV=1`; 403 otherwise; no confirmation)

## ADM-01 / ADM-02 / ADM-03 template user pages (fake data)

- ADM-01 [Add] / [Import] / [Export] → nothing
- ADM-01 [All | Accepts Marketing | Prospect | Returning], [Search customers], [Sort By], [select] → ADM-01
- ADM-01 [name] / [arrow] → OTH-02 (literal `/app/customers/:customerId`)
- ADM-01 [pencil] → OTH-03
- ADM-02 [Customers] → OTH-01; [Edit] → OTH-03; [Actions], [Create Invoice], [Resend Due Invoices],
  [Reset Password], [Send email], [Delete Account] → nothing; [Details | Invoices | Logs] → ADM-02
- ADM-03 [Customers] → OTH-01; [Update] → ADM-03 (fake toast, nothing saved); [Cancel] → OTH-02

## ADM-06 Account (template)

- ADM-06 [General | Team | Notifications | Security] → ADM-06 tabs; every other button → nothing

```mermaid
flowchart LR
  SHELL[SHELL-01 account menu] -->|Authorization| A4[ADM-04 Authorization]
  SHELL -->|Demo Config| A5[ADM-05 Demo Config]
  SHELL -.->|Profile disabled| A6[ADM-06 Account]
  REG[SHELL-03 Register] --> EMPTY((/app empty))
  LOGIN[SHELL-02 Login] -->|unverified| UNV[/auth/unverified/]
  A4 -->|authorize| HOME[HOME-01]
  URL((URL only)) --> A1[ADM-01 Users fake] & A6
  A1 --> O2[OTH-02] & O3[OTH-03]
  A2[ADM-02] --> O1[OTH-01] & O3
  A3[ADM-03] --> O1 & O2
```
