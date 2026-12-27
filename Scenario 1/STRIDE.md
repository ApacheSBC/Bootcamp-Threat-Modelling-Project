# STRIDE threat model

STRIDE analyses six classes of threat. This table maps the original scenario to modelled risks, affected flows, assets and controls without claiming any vulnerability exists.

| STRIDE class | Modelled risk | Affected flows | Assets | Proposed controls |
|---|---|---|---|---|
| S — Spoofing | R02 — Weak authentication / identity misuse | F01, F04 | A01, A02, A03 | C02 |
| T — Tampering | R03 — Vulnerable exposed application or dependencies | F02 | A01, A02, A03 | C03 |
| T — Tampering | R07 — Unauthorised or invalid patient-record modification | F02, F03, F04 | A01, A02, A03 | C07 |
| R — Repudiation | R04 — Insufficient accountability and monitoring | F05 | A04 | C04 |
| I — Information disclosure | R01 — Sensitive data in transit | F01, F02, F03 | A01, A02, A03 | C01 |
| I — Information disclosure | R06 — Unauthorised access to patient records or admin functions | F01, F02, F03, F04 | A01, A02, A03 | C06 |
| I — Information disclosure | R08 — Unexpected workload egress or data disclosure | F02, F03 | A01, A02, A03 | C08 |
| D — Denial of service | R05 — Failure to restore service and data | F06 | A01, A05 | C05 |
| D — Denial of service | R09 — Service disruption through abuse or overload | F01, F02 | A01, A02, A03 | C09 |
| E — Elevation of privilege | R02 — Weak authentication / identity misuse | F01, F04 | A01, A02, A03 | C02 |
| E — Elevation of privilege | R03 — Vulnerable exposed application or dependencies | F02 | A01, A02, A03 | C03 |
| E — Elevation of privilege | R06 — Unauthorised access to patient records or admin functions | F01, F02, F03, F04 | A01, A02, A03 | C06 |

See [data flow diagram](../Data%20Flow%20Diagram.md), [risk summary](Risk%20Summary.md) and [proposed control checks](Controls%20Required.md).

Generated from the [model](../model/threat-model.json).
