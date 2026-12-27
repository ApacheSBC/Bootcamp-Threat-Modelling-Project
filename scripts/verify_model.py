"""Offline traceability, risk-scoring and documentation consistency checks."""
import argparse
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
MODEL = "model/threat-model.json"
STRIDE = {"S": "Spoofing", "T": "Tampering", "R": "Repudiation",
          "I": "Information disclosure", "D": "Denial of service", "E": "Elevation of privilege"}
DOCUMENTS = ("README.md", "HLD.md", "Data Flow Diagram.md", "Inherent Risk Assessment.md",
             "Scenario 1/README.md", "Scenario 1/Attacker Flow.md",
             "Scenario 1/MITRE ATT&CK Sequence Summary.md", "Scenario 1/STRIDE.md",
             "Scenario 1/Risk Summary.md", "Scenario 1/Controls Required.md")


def risk_rating(score):
    return "High" if score >= 6 else "Medium" if score >= 3 else "Low"


def index(rows, prefix):
    if not isinstance(rows, list) or not rows:
        raise ValueError(f"Missing {prefix} entries")
    result = {}
    for row in rows:
        key = row["id"]
        if not re.fullmatch(prefix + r"\d{2}", key) or key in result:
            raise ValueError(f"Invalid or duplicate ID: {key}")
        result[key] = row
    return result


def refs(values, targets, label):
    if not isinstance(values, list) or not values or len(set(values)) != len(values) or not set(values) <= targets.keys():
        raise ValueError(f"Invalid reference: {label}")


def required_text(value):
    return isinstance(value, str) and bool(value.strip()) and not any(c in value for c in ("|", "\n"))


def validate(model):
    if model.get("schema_version") != 1 or model.get("scenario") != "Solaris Health 360":
        raise ValueError("Invalid model schema or scenario")
    assets = index(model["assets"], "A")
    boundaries = index(model["boundaries"], "B")
    flows = index(model["flows"], "F")
    risks = index(model["risks"], "R")
    controls = index(model["controls"], "C")
    tests = index(model["acceptance_tests"], "V")
    for item in [*assets.values(), *boundaries.values(), *flows.values()]:
        if not required_text(item["label"]):
            raise ValueError(f"Missing label: {item['id']}")
    for flow in flows.values():
        refs([flow["boundary"]], boundaries, flow["id"])
        refs(flow["assets"], assets, flow["id"])
        if flow["status"] not in {"assumed", "proposed"}:
            raise ValueError("Unexpected flow status")
    covered = set()
    for rid, risk in risks.items():
        refs(risk["flows"], flows, rid)
        refs(risk["controls"], controls, rid)
        refs(risk["stride"], STRIDE, rid)
        covered.update(risk["stride"])
        if any(type(risk[k]) is not int or risk[k] not in (1, 2, 3) for k in ("likelihood", "impact")):
            raise ValueError(f"Invalid score input: {rid}")
        score = risk["likelihood"] * risk["impact"]
        if type(risk["score"]) is not int or risk["score"] != score or risk["rating"] != risk_rating(score):
            raise ValueError(f"Inconsistent risk score: {rid}")
        if risk["status"] != "open" or risk["residual"] != "not_assessed":
            raise ValueError(f"Unsupported risk disposition: {rid}")
        if not all(required_text(risk[k]) for k in ("title", "rationale")):
            raise ValueError(f"Missing rationale: {rid}")
        if any(controls[c]["risk_id"] != rid for c in risk["controls"]):
            raise ValueError(f"Unmatched control link: {rid}")
    if covered != set(STRIDE):
        raise ValueError("Incomplete STRIDE coverage")
    for cid, ctrl in controls.items():
        refs([ctrl["risk_id"]], risks, cid)
        refs(ctrl["acceptance_tests"], tests, cid)
        if cid not in risks[ctrl["risk_id"]]["controls"] or any(tests[t]["control_id"] != cid for t in ctrl["acceptance_tests"]):
            raise ValueError(f"Unmatched control/test link: {cid}")
        if ctrl["status"] != "proposed" or not required_text(ctrl["description"]):
            raise ValueError(f"Unsupported control status: {cid}")
    for tid, test in tests.items():
        refs([test["control_id"]], controls, tid)
        if tid not in controls[test["control_id"]]["acceptance_tests"] or test["status"] != "not_executed" or not required_text(test["expected_evidence"]):
            raise ValueError(f"Unsupported acceptance-test evidence: {tid}")
    if set(assets) != {a for f in flows.values() for a in f["assets"]}:
        raise ValueError("Unreferenced asset")
    if set(boundaries) != {f["boundary"] for f in flows.values()}:
        raise ValueError("Unreferenced boundary")
    return assets, boundaries, flows, risks, controls, tests


def rendered(model):
    assets, boundaries, flows, risks, controls, tests = validate(model)
    risk_lines = ["# Risk summary", "",
                  "All risks are open and inherent ratings are hypothetical. Residual risk is not assessed; no risk has been accepted.",
                  "", "| Risk | STRIDE | Flows | L × I | Rating | Rationale | Control |",
                  "|---|---|---|---|---|---|---|"]
    for r in risks.values():
        risk_lines.append(f"| {r['id']} — {r['title']} | {', '.join(r['stride'])} | {', '.join(r['flows'])} | {r['likelihood']} × {r['impact']} = {r['score']} | {r['rating']} | {r['rationale']} | {', '.join(r['controls'])} |")
    risk_lines += ["", "See [scoring method](../Inherent%20Risk%20Assessment.md) and [controls and acceptance criteria](Controls%20Required.md).",
                   "", "Generated from the [model](../model/threat-model.json); run the verifier to check consistency.", ""]
    ctrl_lines = ["# Required controls and acceptance criteria", "",
                  "These are proposed controls and future acceptance checks for an authorised synthetic lab. No control is implemented or test executed in this documentation-only repository.",
                  "", "| Control | Risk | Proposed design control | Acceptance criterion and expected evidence |",
                  "|---|---|---|---|"]
    for c in controls.values():
        checks = "; ".join(f"{t}: {tests[t]['expected_evidence']}" for t in c["acceptance_tests"])
        ctrl_lines.append(f"| {c['id']} | {c['risk_id']} | {c['description']} | {checks} |")
    ctrl_lines += ["", "All C-series controls are proposed; all V-series checks are not executed. Actual verification evidence is required before changing status or assessing residual risk.",
                   "", "Generated from the [model](../model/threat-model.json); see [risk summary](Risk%20Summary.md).", ""]
    stride_lines = ["# STRIDE threat model", "",
                    "STRIDE analyses six classes of threat. This table maps the original scenario to modelled risks, affected flows, assets and controls without claiming any vulnerability exists.",
                    "", "| STRIDE class | Modelled risk | Affected flows | Assets | Proposed controls |",
                    "|---|---|---|---|---|"]
    for code, name in STRIDE.items():
        for r in risks.values():
            if code in r["stride"]:
                asset_ids = sorted({a for f in r["flows"] for a in flows[f]["assets"]})
                stride_lines.append(f"| {code} — {name} | {r['id']} — {r['title']} | {', '.join(r['flows'])} | {', '.join(asset_ids)} | {', '.join(r['controls'])} |")
    stride_lines += ["", "See [data flow diagram](../Data%20Flow%20Diagram.md), [risk summary](Risk%20Summary.md) and [proposed control checks](Controls%20Required.md).",
                     "", "Generated from the [model](../model/threat-model.json).", ""]
    return {"Scenario 1/Risk Summary.md": "\n".join(risk_lines),
            "Scenario 1/Controls Required.md": "\n".join(ctrl_lines),
            "Scenario 1/STRIDE.md": "\n".join(stride_lines)}


def verify(root):
    root = root.resolve()
    model = json.loads((root / MODEL).read_text(encoding="utf-8"))
    assets, boundaries, flows, risks, controls, tests = validate(model)
    for path, expected in rendered(model).items():
        if (root / path).read_text(encoding="utf-8") != expected:
            raise ValueError(f"Generated document is stale: {path}")
    for path in DOCUMENTS:
        doc = root / path
        content = doc.read_text(encoding="utf-8")
        if sum(line.startswith("```") for line in content.splitlines()) % 2:
            raise ValueError(f"Unclosed fenced code block: {path}")
        for target in re.findall(r"\]\(([^)]+)\)", content):
            u = urlsplit(target)
            if u.scheme or u.netloc or not u.path:
                continue
            resolved = (doc.parent / unquote(u.path)).resolve()
            if not resolved.is_relative_to(root) or not resolved.is_file():
                raise ValueError(f"Invalid local link in {path}: {target}")
    dfd = (root / "Data Flow Diagram.md").read_text(encoding="utf-8")
    hld = (root / "HLD.md").read_text(encoding="utf-8")
    if any(f not in dfd for f in flows) or any(b not in dfd or b not in hld for b in boundaries) or any(a not in dfd for a in assets):
        raise ValueError("Missing diagram model identifier")
    return len(assets), len(boundaries), len(flows), len(risks), len(controls), len(tests)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--render", action="store_true", help="Regenerate the three structured Markdown tables")
    args = parser.parse_args()
    if args.render:
        model = json.loads((ROOT / MODEL).read_text(encoding="utf-8"))
        for path, content in rendered(model).items():
            (ROOT / path).write_text(content, encoding="utf-8")
    counts = verify(ROOT)
    print("PASS:", ", ".join(f"{count} {label}" for count, label in zip(counts, ("assets", "boundaries", "flows", "risks", "controls", "proposed acceptance checks"))))
    print("Offline document consistency only; no attack, deployed control or live acceptance test executed.")


if __name__ == "__main__":
    main()
