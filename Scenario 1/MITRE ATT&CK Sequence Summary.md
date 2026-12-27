# Conditional MITRE ATT&CK crosswalk

The cyber kill chain and MITRE ATT&CK describe different aspects of adversary behaviour; they are not interchangeable. This crosswalk uses the official Enterprise ATT&CK technique names as reference labels, not a verified incident timeline. Detection ideas are hypotheses that require application and environment telemetry.

| Technique | Conditional relevance | Potential defensive telemetry | Risk |
|---|---|---|---|
| [T1566 — Phishing](https://attack.mitre.org/techniques/T1566/) | Original scenario proposed deceptive communication; exact delivery mechanism was not established. | User-reported messages, identity alerts; correlate with authenticated activity. | R02 |
| [T1190 — Exploit Public-Facing Application](https://attack.mitre.org/techniques/T1190/) | Relevant only if the exposed service has a reachable weakness that grants access. | Dependency inventory, authorised scanning findings, application error and request anomalies. | R03 |
| [T1078 — Valid Accounts](https://attack.mitre.org/techniques/T1078/) | Applicable if an existing account is actually misused; phishing alone is not proof. | New or unusual sessions, privilege changes and denied actions. | R02, R06 |
| [T1136 — Create Account](https://attack.mitre.org/techniques/T1136/) | Original notes mentioned possible unauthorised account creation for persistence; no account was observed. | Account provisioning and privileged change audit events. | R04, R06 |
| [T1041 — Exfiltration Over C2 Channel](https://attack.mitre.org/techniques/T1041/) | Applicable only if an existing command-and-control channel is used to transfer data. | Unapproved egress, volume anomalies and access events; investigate with context. | R08 |
| [T1565.001 — Stored Data Manipulation](https://attack.mitre.org/techniques/T1565/001/) | Applicable only if stored patient records are actually manipulated. | Authorised-change audit trail, unexpected record changes and integrity checks. | R07 |

The original mappings to a command interpreter, execution through API, web-service C2, tool transfer and execution-flow hijacking were not retained: the narrative did not establish the corresponding technique-specific conditions. References checked against the linked official MITRE Enterprise ATT&CK pages on 25 December 2026.

All mapped behaviours are hypothetical. No attack, detection, procedure, alert or control result is claimed.
