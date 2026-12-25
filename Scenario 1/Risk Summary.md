# Risk summary

All risks are open and inherent ratings are hypothetical. Residual risk is not assessed; no risk has been accepted.

| Risk | STRIDE | Flows | L × I | Rating | Rationale | Control |
|---|---|---|---|---|---|---|
| R01 — Sensitive data in transit | I | F01, F02, F03 | 2 × 3 = 6 | High | Health and identity data cross modelled boundaries; transport protections were not established. | C01 |
| R02 — Weak authentication / identity misuse | S, E | F01, F04 | 3 × 3 = 9 | High | The public login and assumed privileged role expose a meaningful identity opportunity in the model. | C02 |
| R03 — Vulnerable exposed application or dependencies | T, E | F02 | 3 × 2 = 6 | High | A public-facing frontend and third-party libraries were part of the exercise; the score assumes immediate component-level impact, not proven access to patient records. | C03 |
| R04 — Insufficient accountability and monitoring | R | F05 | 2 × 3 = 6 | High | No audit implementation or event retention was established; a missing trail would impair investigation of sensitive changes. | C04 |
| R05 — Failure to restore service and data | D | F06 | 2 × 3 = 6 | High | The model depends on the database; no verified backup or recovery process was documented. | C05 |
| R06 — Unauthorised access to patient records or admin functions | I, E | F01, F02, F03, F04 | 2 × 3 = 6 | High | The assumed user and admin roles share application entry points; object-level permission checks were not evidenced. | C06 |
| R07 — Unauthorised or invalid patient-record modification | T | F02, F03, F04 | 2 × 3 = 6 | High | The original scenario considered record manipulation; integrity of writes and input validation were unspecified. | C07 |
| R08 — Unexpected workload egress or data disclosure | I | F02, F03 | 2 × 3 = 6 | High | The original threat narrative included an external control channel; no legitimate need or actual connection was verified. | C08 |
| R09 — Service disruption through abuse or overload | D | F01, F02 | 2 × 3 = 6 | High | The public interface was assumed reachable and the original STRIDE model raised overload; capacity and rate limits were unknown. | C09 |

See [scoring method](../Inherent%20Risk%20Assessment.md) and [controls and acceptance criteria](Controls%20Required.md).

Generated from the [model](../model/threat-model.json); run the verifier to check consistency.
