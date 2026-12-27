# Inherent risk assessment

## Method

The original assessment identified sensitive personal/health information and a quantity of “10,000”, without establishing the unit, actual data count, implementation or operating environment. This retrospective treats that quantity as an unverified scenario input; it does not calculate financial penalties, assert regulatory violations or claim a breach.

Inherent risk is the hypothetical exposure **before** the proposed controls. Score = likelihood × impact. Ratings are qualitative judgements based on the stated model, not measured incidents or statistical probabilities.

| Score | Likelihood | Impact |
|---|---|---|
| 1 | Low: limited opportunity under modelled conditions | Low: contained disruption or limited non-sensitive effect |
| 2 | Medium: plausible if a modelled control or boundary fails | Medium: material but limited data or service impact |
| 3 | High: an assumed exposed surface or routine access creates meaningful opportunity | High: substantial sensitive data, clinical-record integrity or essential service impact |

| Likelihood \\ Impact | 1 | 2 | 3 |
|---|---|---|---|
| 1 | 1 Low | 2 Low | 3 Medium |
| 2 | 2 Low | 4 Medium | 6 High |
| 3 | 3 Medium | 6 High | 9 High |

High risks are prioritised for design review; Medium risks remain open for remediation; Low risks are still recorded and reviewed. No rating implies a confirmed vulnerability. Residual risk is not calculated until controls and acceptance evidence exist; no risk has been accepted.

See [risk summary](Scenario%201/Risk%20Summary.md) for all nine scored risks and their rationale, and [required controls](Scenario%201/Controls%20Required.md) for proposed verification.
