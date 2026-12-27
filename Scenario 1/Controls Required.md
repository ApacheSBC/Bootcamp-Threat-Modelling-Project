# Required controls and acceptance criteria

These are proposed controls and future acceptance checks for an authorised synthetic lab. No control is implemented or test executed in this documentation-only repository.

| Control | Risk | Proposed design control | Acceptance criterion and expected evidence |
|---|---|---|---|
| C01 | R01 | Require authenticated encrypted transport across applicable links. Avoid sensitive data in URLs and logs. | V01: In an authorised synthetic lab, review TLS configuration and demonstrate cleartext or untrusted sessions are rejected; verify no record contents or credentials in logs. |
| C02 | R02 | Require strong authentication, MFA for privileged access, secure sessions and account lifecycle controls; provide phishing awareness. | V02: Synthetic users with missing or invalid MFA cannot perform privileged actions; logout and session expiry behave as designed; failed login events appear without credentials. |
| C03 | R03 | Maintain an inventory and patching policy; scan dependencies and code in CI; evaluate WAF as an additional layer, not a substitute for fixes. | V03: In a throwaway build, a deliberately failing dependency/security policy fixture blocks CI; a corrected fixture passes; review inventory and remediation evidence. |
| C04 | R04 | Generate minimised identity, access-denial and record-change events; restrict and protect logs, and define alert ownership and retention. | V04: Synthetic allowed/denied access and record changes produce correlated events; a normal user cannot read or modify audit records; logs do not include sensitive content. |
| C05 | R05 | Maintain protected backups with restricted restore access and agreed recovery objectives; rehearse recovery with fictional data. | V05: Restore a disposable database from a synthetic backup in an isolated environment; compare expected record counts and integrity and assess against agreed objectives. |
| C06 | R06 | Enforce least privilege and server-side record-level and role-based authorisation at each operation; use narrow database permissions. | V06: In a synthetic lab, one user cannot view or modify another user's record or invoke admin functions; verify authorised operations still succeed. |
| C07 | R07 | Validate input at the backend, parameterise database access, apply transactional updates and audit authorised record changes. | V07: Reject invalid or unauthorised synthetic record updates; verify valid changes remain consistent and an injected transaction failure leaves data unchanged. |
| C08 | R08 | Restrict outbound network access to specifically approved destinations and monitor blocked egress and unusual data access; do not assume encryption prevents exfiltration. | V08: In an isolated simulation with inert endpoints, verify unapproved outbound traffic is blocked and logged; approved necessary paths remain functional. |
| C09 | R09 | Use request and resource limits, proportionate rate limiting, health checks and monitored capacity; define recovery response. | V09: Use bounded local synthetic load to demonstrate the chosen rate/resource limit and service recovery without affecting any external service. |

All C-series controls are proposed; all V-series checks are not executed. Actual verification evidence is required before changing status or assessing residual risk.

Generated from the [model](../model/threat-model.json); see [risk summary](Risk%20Summary.md).
