# Scenario 1 — potential compromise of Solaris Health 360

The original exercise proposed phishing, exploitation of an exposed web application, persistence and possible theft or modification of sensitive health records. This is a **fictional threat scenario**, not a reported incident. The following analysis treats phishing and exploitation as alternative entry hypotheses; neither establishes backend compromise by itself.

## Defensive questions

1. **Exposure:** Is the application reachable through its intended frontend, and are dependencies maintained?
2. **Identity:** Could a compromised user or administrator session grant unintended access?
3. **Boundary:** Could an authenticated or compromised component bypass the backend's record-level permissions?
4. **Impact:** Could records be read or changed without authorisation, or could unavailable services disrupt access?
5. **Response:** What telemetry would justify investigation, containment, recovery and escalation?

Each question links to the [scenario flow](Attacker%20Flow.md), [STRIDE analysis](STRIDE.md), [risk register](Risk%20Summary.md) and [control acceptance criteria](Controls%20Required.md). The [ATT&CK reference](MITRE%20ATT%26CK%20Sequence%20Summary.md) is a conditional crosswalk, not proof of adversary activity.

The original source alternated between “Solari” and “Solaris”; this retrospective uses the title “Solaris Health 360” consistently. No external host, application, account or real patient was investigated.
