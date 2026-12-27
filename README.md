# Solaris Health 360 — threat modelling case study

[![Threat model validation](https://github.com/ApacheSBC/Bootcamp-Threat-Modelling-Project/actions/workflows/validate.yml/badge.svg)](https://github.com/ApacheSBC/Bootcamp-Threat-Modelling-Project/actions/workflows/validate.yml)

A defensive threat-modelling exercise for a fictional, internet-facing healthcare application. Based on the original June 2026 bootcamp repository; this December 2026 retrospective makes the architecture, data flows, risks, planned controls and evidence expectations consistent. It is not a real healthcare deployment, incident report, penetration test or compliance assessment.

## Case study

The original scenario described a user interface, an EC2-hosted frontend, a backend, a database containing sensitive health information, and a hypothetical compromise. A command-and-control host was part of the threat narrative, not a legitimate application dependency. The backend and database technology, identity provider, actual access rules, volume of records and implemented protections were not established in the source material.

This model uses those conceptual components, assumes patient and authorised administrative roles for analysis, and adds **proposed** audit and recovery functions to address identified risks. No cloud resources or patient records are needed.

| Deliverable | Purpose |
|---|---|
| [High-level design](HLD.md) | Components, assumptions and trust boundaries |
| [Data flow diagram](Data%20Flow%20Diagram.md) | Healthcare data flows and the boundaries they cross |
| [Inherent risk assessment](Inherent%20Risk%20Assessment.md) | Qualitative scoring and prioritisation |
| [Scenario 1](Scenario%201/README.md) | Conditional threat scenario and defensive decision points |
| [Scenario flow](Scenario%201/Attacker%20Flow.md) | Alternative entry paths and possible impact, not an observed sequence |
| [MITRE ATT&CK mapping](Scenario%201/MITRE%20ATT%26CK%20Sequence%20Summary.md) | Conditional technique references and detection hypotheses |
| [STRIDE model](Scenario%201/STRIDE.md) | Six threat classes mapped to assets, flows and risks |
| [Required controls and checks](Scenario%201/Controls%20Required.md) | Proposed controls and acceptance criteria |
| [Risk summary](Scenario%201/Risk%20Summary.md) | Open risk register, treatment and traceability |
| [Machine-readable model](model/threat-model.json) | Source of truth for identifiers, ratings and traceability |

## Review workflow

```mermaid
flowchart LR
    A["Scope and assumptions"] --> B["Assets and boundaries"] --> C["STRIDE threats"]
    C --> D["Score inherent risks"] --> E["Propose controls"] --> F["Define acceptance evidence"]
```

All nine risks are design-stage hypotheses. Every control is **proposed**, every acceptance test is **not executed**, and residual risk is **not assessed**. No real vulnerability, regulatory breach, fines or compromise is asserted.

## Reproduce the documentation checks

From the repository root with Python 3.11 or later:

```bash
python scripts/verify_model.py
python -m unittest discover -s tests -v
```

The standard-library verifier checks model identifiers, risk scores, complete STRIDE coverage, traceability, local document links and generated tables. GitHub Actions runs the same checks and stores results. It does not execute attack scenarios, test a real application, prove control effectiveness or validate rendered Mermaid graphics.

**Relevant skills:** Secure by Design, threat modelling, STRIDE, risk assessment, MITRE ATT&CK, data-flow analysis, security requirements and evidence-based verification.
