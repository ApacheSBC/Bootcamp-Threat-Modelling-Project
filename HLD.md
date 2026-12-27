# High-level design

## Scope and assumptions

The original bootcamp model identified a user interface, EC2 frontend, backend and database. These are conceptual components, not verified deployed resources. The following architecture separates legitimate application paths from the hypothetical threat scenario. No external control server is part of the intended design.

```mermaid
flowchart LR
    subgraph Z0["Untrusted client zone"]
        U["Patient / user"]
        ADM["Authorised administration role (assumed)"]
    end
    subgraph Z1["Public application zone"]
        WEB["Frontend (EC2 assumption)"]
    end
    subgraph Z2["Private application zone (proposed boundary)"]
        API["Backend / policy enforcement"]
    end
    subgraph Z3["Restricted data zone (proposed boundary)"]
        DB[("Patient and account data")]
    end
    subgraph Z4["Security and recovery zone (proposed)"]
        LOG[("Minimised audit records")]
        BAK[("Protected backups")]
    end
    U -->|"B01: user requests"| WEB
    ADM -->|"B01: privileged requests"| WEB
    WEB -->|"B02: service requests"| API
    API -->|"B03: authorised data access"| DB
    API -.->|"B04: audit events"| LOG
    DB -.->|"B04: backup copies"| BAK
```

- **B01:** Client-to-public application; authenticate sessions and protect data in transit.
- **B02:** Public-to-private service boundary; authenticate the service, validate requests and limit ingress.
- **B03:** Application-to-data boundary; narrow database permissions, enforce record authorisation and protect sensitive data.
- **B04:** Security and recovery boundary; proposed restricted audit and backup access, isolated retention and recovery tests.

The role and component names represent modelling assumptions. Network zones, logging, backups, TLS and access policies are desired safeguards, not evidence that these protections already operate. The model does not prescribe additional AWS services or imply deployment.

See [data flows](Data%20Flow%20Diagram.md) and [risk assessment](Inherent%20Risk%20Assessment.md).
