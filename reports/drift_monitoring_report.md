# Drift Monitoring Report

Population Stability Index (PSI) is calculated on the temporal train/test split for core feature-store columns.

```json
{
  "amount": 0.011630260879112056,
  "amount_log": 0.011630260879112056,
  "cross_border_flag": 0.0,
  "rule_risk_prior": 0.7256386140261486,
  "txn_count_prior": 4.92136638473868,
  "amount_sum_prior": 4.309318323133985,
  "failed_txn_rate_prior": 0.0,
  "amount_zscore_account": 0.9383167551568087
}
```

Interpretation guide: PSI below 0.10 is usually treated as low shift, 0.10-0.25 as moderate review, and above 0.25 as high shift requiring investigation. These thresholds are heuristic and should be replaced by organization-specific standards in production.
