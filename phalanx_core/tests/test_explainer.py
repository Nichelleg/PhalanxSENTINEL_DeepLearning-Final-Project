"""Tests for the NLP alert-explanation module (owner: Njeh Ababio)."""
from agents.explainer.explain_alerts import explain, grounded_brief, severity


def _alert(tid="T0855", detector="agent3_neural_net", score=0.94, tp=True):
    return {
        "detector": detector, "alert_score": score, "is_true_positive": tp,
        "scenario_id": 3, "ground_truth_attack_class": tid,
        "attack_mappings": [{
            "technique_id": tid, "name": "Unauthorized Command Message",
            "frameworks": {"nist_csf_2_0": ["DE.CM-01"],
                           "iec_62443_3_3": ["SR 2.1"],
                           "mitre_d3fend": ["D3-UAC"]},
        }],
    }


def test_explain_structure():
    e = explain(_alert())
    for k in ("technique_id", "severity", "operator_brief", "generation_method"):
        assert k in e
    assert e["technique_id"] == "T0855"
    assert isinstance(e["operator_brief"], str) and len(e["operator_brief"]) > 20


def test_grounded_brief_names_technique_and_control():
    b = grounded_brief(_alert())
    assert "T0855" in b
    assert "IEC 62443" in b or "NIST CSF" in b


def test_severity_bands():
    assert severity(0.95, True) == "High"
    assert severity(0.75, False) == "Medium"
    assert severity(0.40, False) == "Low"


def test_handles_no_mapping():
    a = _alert(); a["attack_mappings"] = []
    e = explain(a)
    assert e["technique_id"] is None
    assert len(e["operator_brief"]) > 10
