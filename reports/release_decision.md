# Release Decision

Decision: **BLOCK**

```json
{
  "decision": "BLOCK",
  "checks": {
    "pr_auc_lift": 0.01596376355827589,
    "precision_at_5pct_lift": 0.03125,
    "loss_capture_lift": 0.019989860712513297,
    "ece": 0.11470205227727501,
    "p95_latency_ms": 4.475903800175729,
    "feature_null_rate": 0.0,
    "unsupported_claim_rate": 1.0,
    "utility_lift": 0.006324410027364613
  },
  "pass_flags": {
    "pr_auc_lift": true,
    "precision_at_5pct_lift": true,
    "loss_capture_lift": true,
    "ece": true,
    "p95_latency_ms": true,
    "feature_null_rate": true,
    "unsupported_claim_rate": false,
    "utility_lift": true
  }
}
```

The unsupported-claim gate counts investigations flagged for insufficient evidence, including abstentions. The demo checks five cases. This decision applies only to the local reference framework.
