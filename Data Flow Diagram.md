# Data flow diagram

The original entity-relationship sketch used retail orders and invoices, which did not match the healthcare scenario. This replacement models the actual scope of the hypothetical healthcare system. Trust boundaries are labelled B01–B04; solid lines represent assumed business flows and dashed lines represent proposed support flows.

```mermaid
flowchart LR
    subgraph Z0["Client zone"]
        U["Patient / user"]
        ADM["Authorised administrator"]
    end
    subgraph Z1["Public zone"]
        WEB["P1: Web frontend"]
    end
    subgraph Z2["Private application zone"]
        API["P2: Backend access checks"]
    end
    subgraph Z3["Restricted data zone"]
        DB[("D1: Patient and account records")]
    end
    subgraph Z4["Proposed security and recovery zone"]
        LOG[("D2: Audit events")]
        BAK[("D3: Backup copies")]
    end
    U <-->|"F01 · B01: login and own-record views"| WEB
    ADM <-->|"F04 · B01: privileged requests/results"| WEB
    WEB <-->|"F02 · B02: service request/response"| API
    API <-->|"F03 · B03: scoped data read/write"| DB
    API -.->|"F05 · B04: minimised event"| LOG
    DB -.->|"F06 · B04: protected backup"| BAK
```

| Flow | Data and direction | Boundary | Status |
|---|---|---|---|
| F01 | User requests, authentication data and own-record responses between client and frontend | B01 | Assumed |
| F02 | Authenticated application requests and authorised results between frontend and backend | B02 | Assumed |
| F03 | Record reads and permitted changes between backend and database | B03 | Assumed |
| F04 | Privileged administrative requests and results between assumed admin role and frontend | B01 | Assumed |
| F05 | Minimised authentication, authorisation and change events from backend to audit store | B04 | Proposed |
| F06 | Protected patient/account data backups from restricted database to backup store | B04 | Proposed |

Assets:

| ID | Asset | Security concern |
|---|---|---|
| A01 | Patient and health records, account identifiers | Confidentiality, integrity and privacy |
| A02 | Credentials and session/identity material | Confidentiality and integrity |
| A03 | Application services, code and configuration | Integrity and availability |
| A04 | Audit records (proposed) | Confidentiality, integrity and accountability |
| A05 | Backup copies (proposed) | Confidentiality, integrity and recoverability |

No legitimate outbound connection to an attacker-controlled system is included. Unauthorised egress is modelled as a conditional threat, not a normal flow. Data volume, data-controller arrangements and retention policy are unknown.

See [high-level design](HLD.md) and [STRIDE](Scenario%201/STRIDE.md).
