# Explainability Report

## Summary

```json
{
  "status": "PASS",
  "method": "permutation_importance_average_precision",
  "rows_evaluated": 600,
  "artifact": "outputs/feature_importance.csv",
  "claim_boundary": "Local explainability diagnostic only; not a formal SHAP/enterprise model-risk explanation package."
}
```

## Top local feature attribution diagnostics

| feature                 |   importance_mean_pr_auc_drop |   importance_std |
|:------------------------|------------------------------:|-----------------:|
| amount                  |                        0.3020 |           0.0134 |
| amount_log              |                        0.2005 |           0.0210 |
| high_risk_corridor_flag |                        0.0128 |           0.0052 |
| failed_txn_rate_prior   |                        0.0096 |           0.0046 |
| rule_risk_prior         |                        0.0053 |           0.0025 |
| txn_count_prior         |                        0.0024 |           0.0015 |
| amount_sum_prior        |                        0.0006 |           0.0083 |
| new_beneficiary_flag    |                        0.0000 |           0.0000 |

This report provides local permutation-importance diagnostics for the operating champion. It is intended for model-review discussion, not as a substitute for enterprise-approved explainability tooling.
