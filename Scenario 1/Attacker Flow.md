# Conditional scenario flow and defensive decision points

The original exercise used the cyber kill chain to organise possible attacker activity. The revised diagram is a defensive, conceptual flow: alternative entry conditions are hypotheses, and escalation and impact require additional unverified failures. It does not give exploitation steps.

```mermaid
flowchart TD
    OBS["Exposure / identity risk is identified"]
    P["Hypothesis: phishing or identity compromise"]
    W["Hypothesis: public application weakness"]
    G1{"Identity or application control fails?"}
    STOP1["Mitigate entry risk; review telemetry"]
    A["Possible unauthorised access"]
    G2{"Record authorisation or service boundary fails?"}
    STOP2["Restrict access; investigate and contain"]
    D["Possible data disclosure or manipulation"]
    O["Possible disruption or unauthorised egress"]
    R["Assess telemetry, containment and recovery needs"]
    OBS --> P
    OBS --> W
    P --> G1
    W --> G1
    G1 -->|"No"| STOP1
    G1 -->|"Hypothetically yes"| A
    A --> G2
    G2 -->|"No"| STOP2
    G2 -->|"Hypothetically yes"| D
    A --> O
    D --> R
    O --> R
```

| Decision point | Defensive focus | Reference |
|---|---|---|
| Entry condition | MFA, session checks, dependency assessment, input handling | R02, R03, R07 |
| Service/record boundary | Least privilege and object-level authorisation | R06, R07 |
| Possible disclosure | TLS, scoped data access and restricted outbound connectivity | R01, R06, R08 |
| Disruption or tampering | Capacity protection, protected recovery, record integrity | R05, R07, R09 |
| Investigation | Minimise and protect audit events; validate before escalating | R04 |

There is no observed command-and-control connection, compromise, data loss or downtime. Any investigation should be authorised and use a controlled lab with fictional records.
