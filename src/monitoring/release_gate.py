from __future__ import annotations

import math
from numbers import Real

from src.specialty.final_policy_selector import operating_utility


def evaluate_release_gates(final_metrics: dict, baseline_metrics: dict, gates: dict) -> dict:
    """Block missing or invalid evidence, and require every configured gate for PASS."""
    config = gates.get("release_gates", gates)
    metrics = {
        "pr_auc_lift": ("pr_auc", "min_pr_auc_lift_vs_baseline"),
        "precision_at_5pct_lift": ("precision_at_capacity", "min_precision_at_5pct_lift_vs_baseline"),
        "loss_capture_lift": ("fraud_loss_capture_rate", "min_loss_capture_lift_vs_baseline"),
    }
    limits = {
        "ece": "max_ece",
        "p95_latency_ms": "max_p95_latency_ms",
        "feature_null_rate": "max_feature_null_rate",
        "unsupported_claim_rate": "max_unsupported_claim_rate",
    }
    invalid = []
    for prefix, data in [("candidate", final_metrics), ("baseline", baseline_metrics)]:
        required = [name for name, _ in metrics.values()] + (list(limits) if prefix == "candidate" else ["ece"])
        for name in required:
            value = data.get(name)
            if (not isinstance(value, Real) or isinstance(value, bool) or not math.isfinite(value)
                    or value < 0 or (name != "p95_latency_ms" and value > 1)):
                invalid.append(f"{prefix}.{name}")

    expected = {key for _, key in metrics.values()} | set(limits.values())
    for name in expected | set(config):
        value = config.get(name)
        if (name not in expected or not isinstance(value, Real) or isinstance(value, bool)
                or not math.isfinite(value) or value < (-1 if name.startswith("min_") else 0)
                or (name != "max_p95_latency_ms" and value > 1)):
            invalid.append(f"threshold.{name}")
    if invalid:
        return {"decision": "BLOCK", "checks": {}, "pass_flags": {"valid_evidence": False},
                "invalid_fields": sorted(invalid)}

    checks, flags = {}, {}
    for name, (metric, threshold) in metrics.items():
        checks[name] = final_metrics[metric] - baseline_metrics[metric]
        flags[name] = checks[name] >= config[threshold]
    for metric, threshold in limits.items():
        checks[metric] = final_metrics[metric]
        flags[metric] = checks[metric] <= config[threshold]
    checks["utility_lift"] = operating_utility(final_metrics) - operating_utility(baseline_metrics)
    flags["utility_lift"] = checks["utility_lift"] >= -0.005
    if not flags["utility_lift"] or not all(flags[metric] for metric in limits):
        decision = "BLOCK"
    elif all(flags.values()):
        decision = "PASS"
    else:
        decision = "REVIEW"
    return {"decision": decision, "checks": checks, "pass_flags": flags}
