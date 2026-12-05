# Breadboard: OTH (OTH-01 … OTH-07)

Pages not reachable from the menu. Places are screens; affordances in `[brackets]`; `→` is a
connection.

| Screen | Works? | Shows | Linked from |
|---|---|---|---|
| OTH-01 `/app/customers` | renders; fake data | template customer list | ADM-02/03, OTH-02/03 back links |
| OTH-02 `/app/customers/[id]` | renders; fake data | template customer detail | ADM-01 / OTH-01 rows, ADM-03 / OTH-03 Cancel |
| OTH-03 `/app/customers/[id]/edit` | renders; fake save | template customer form | ADM-01 / OTH-01 pencils, ADM-02 / OTH-02 Edit |
| OTH-04 `/app/fields-tree` | **works** | session project's element tree | nothing (URL only) |
| OTH-05 `/app/fluree` | no (no Fluree server) | "No Data !" | nothing |
| OTH-06 `/app/fluree-crypt` | no (no Fluree server) | "No Data !" | nothing |
| OTH-07 `/app/fluree-crypt/index2` | no; blank, side effects on render | empty | nothing |

## Connections

- ADM-01 [name] / [arrow] → OTH-02; ADM-01 [pencil] → OTH-03
- OTH-01 [name] / [arrow] → OTH-02; OTH-01 [pencil] → OTH-03
- OTH-02 [Customers] → OTH-01; OTH-02 [Edit] → OTH-03
- OTH-03 [Customers] → OTH-01; OTH-03 [Update] → OTH-03 (fake toast); OTH-03 [Cancel] → OTH-02
- OTH-04 [App] → HOME-01; OTH-04 [node] → OTH-04 (expand/collapse)
- OTH-05 [Set Access] / [Add item] → OTH-05 (Fluree calls fail)
- OTH-06 [Refresh] / [Add item] / [Create DB] → OTH-06 (Fluree calls fail)
- OTH-07: no affordance

```mermaid
flowchart LR
  A1[ADM-01 Users fake] --> O2[OTH-02] & O3[OTH-03]
  O1[OTH-01 Customers] --> O2 & O3
  O2 -->|Customers| O1
  O2 -->|Edit| O3
  O3 -->|Customers| O1
  O3 -->|Cancel| O2
  URL((URL only)) --> O4[OTH-04 Fields tree] & O5[OTH-05 Fluree] & O6[OTH-06 Fluree Crypt] & O7[OTH-07 index2]
  O4 -->|App| HOME[HOME-01]
```
