# Model Monitoring Baseline Report

```json
{
  "status": "PASS",
  "baseline_type": "local_model_monitor_style_baseline",
  "feature_statistics": {
    "amount": {
      "count": 1375,
      "missing_rate": 0.0,
      "mean": 1621.1981018181816,
      "std": 3254.8855192985748,
      "p01": 79.448,
      "p50": 763.64,
      "p99": 14516.791999999992
    },
    "amount_log": {
      "count": 1375,
      "missing_rate": 0.0,
      "mean": 6.69510061900814,
      "std": 1.1128140945914369,
      "p01": 4.387567760539901,
      "p50": 6.639405134829848,
      "p99": 9.582782012746474
    },
    "cross_border_flag": {
      "count": 1375,
      "missing_rate": 0.0,
      "mean": 0.768,
      "std": 0.42226256861802847,
      "p01": 0.0,
      "p50": 1.0,
      "p99": 1.0
    },
    "rule_risk_prior": {
      "count": 1375,
      "missing_rate": 0.0,
      "mean": 0.3510698774202566,
      "std": 0.14255901322415993,
      "p01": 0.1978161114414182,
      "p50": 0.2923362340143619,
      "p99": 0.7685247834990178
    },
    "txn_count_prior": {
      "count": 1375,
      "missing_rate": 0.0,
      "mean": 2.4690909090909092,
      "std": 2.0655975242518365,
      "p01": 0.0,
      "p50": 2.0,
      "p99": 8.0
    },
    "amount_sum_prior": {
      "count": 1375,
      "missing_rate": 0.0,
      "mean": 3739.2761890909096,
      "std": 5461.656440840677,
      "p01": 0.0,
      "p50": 2238.27,
      "p99": 25950.637599999984
    },
    "failed_txn_rate_prior": {
      "count": 1375,
      "missing_rate": 0.0,
      "mean": 0.03548398268398268,
      "std": 0.12821799287777086,
      "p01": 0.0,
      "p50": 0.0,
      "p99": 0.5
    },
    "amount_zscore_account": {
      "count": 1375,
      "missing_rate": 0.0,
      "mean": 1.535775559018804,
      "std": 11.192897536559222,
      "p01": -3.965380193079164,
      "p50": 0.0,
      "p99": 38.519444414479885
    },
    "new_device_flag": {
      "count": 1375,
      "missing_rate": 0.0,
      "mean": 0.144,
      "std": 0.3512174707932295,
      "p01": 0.0,
      "p50": 0.0,
      "p99": 1.0
    },
    "new_beneficiary_flag": {
      "count": 1375,
      "missing_rate": 0.0,
      "mean": 0.29163636363636364,
      "std": 0.454681149521927,
      "p01": 0.0,
      "p50": 0.0,
      "p99": 1.0
    },
    "high_risk_corridor_flag": {
      "count": 1375,
      "missing_rate": 0.0,
      "mean": 0.072,
      "std": 0.25858195764778463,
      "p01": 0.0,
      "p50": 0.0,
      "p99": 1.0
    }
  },
  "feature_constraints": {
    "amount": {
      "max_missing_rate": 0.2,
      "expected_min": 79.448,
      "expected_max": 14516.791999999992,
      "monitoring_action": "review_if_outside_range_or_missing_rate_exceeds_threshold"
    },
    "amount_log": {
      "max_missing_rate": 0.2,
      "expected_min": 4.387567760539901,
      "expected_max": 9.582782012746474,
      "monitoring_action": "review_if_outside_range_or_missing_rate_exceeds_threshold"
    },
    "cross_border_flag": {
      "max_missing_rate": 0.2,
      "expected_min": 0.0,
      "expected_max": 1.0,
      "monitoring_action": "review_if_outside_range_or_missing_rate_exceeds_threshold"
    },
    "rule_risk_prior": {
      "max_missing_rate": 0.2,
      "expected_min": 0.1978161114414182,
      "expected_max": 0.7685247834990178,
      "monitoring_action": "review_if_outside_range_or_missing_rate_exceeds_threshold"
    },
    "txn_count_prior": {
      "max_missing_rate": 0.2,
      "expected_min": 0.0,
      "expected_max": 8.0,
      "monitoring_action": "review_if_outside_range_or_missing_rate_exceeds_threshold"
    },
    "amount_sum_prior": {
      "max_missing_rate": 0.2,
      "expected_min": 0.0,
      "expected_max": 25950.637599999984,
      "monitoring_action": "review_if_outside_range_or_missing_rate_exceeds_threshold"
    },
    "failed_txn_rate_prior": {
      "max_missing_rate": 0.2,
      "expected_min": 0.0,
      "expected_max": 0.5,
      "monitoring_action": "review_if_outside_range_or_missing_rate_exceeds_threshold"
    },
    "amount_zscore_account": {
      "max_missing_rate": 0.2,
      "expected_min": -3.965380193079164,
      "expected_max": 38.519444414479885,
      "monitoring_action": "review_if_outside_range_or_missing_rate_exceeds_threshold"
    },
    "new_device_flag": {
      "max_missing_rate": 0.2,
      "expected_min": 0.0,
      "expected_max": 1.0,
      "monitoring_action": "review_if_outside_range_or_missing_rate_exceeds_threshold"
    },
    "new_beneficiary_flag": {
      "max_missing_rate": 0.2,
      "expected_min": 0.0,
      "expected_max": 1.0,
      "monitoring_action": "review_if_outside_range_or_missing_rate_exceeds_threshold"
    },
    "high_risk_corridor_flag": {
      "max_missing_rate": 0.2,
      "expected_min": 0.0,
      "expected_max": 1.0,
      "monitoring_action": "review_if_outside_range_or_missing_rate_exceeds_threshold"
    }
  },
  "score_distribution": {
    "score_column": "score_final_operating_policy",
    "mean": 0.18395297395953922,
    "std": 0.09749300437999353,
    "p05": 0.11780553268407634,
    "p50": 0.1498134972067982,
    "p95": 0.333765402436133,
    "high_score_rate_0_8": 0.0
  },
  "claim_boundary": "Local monitoring baseline only. Not an active SageMaker Model Monitor schedule unless deployed on AWS."
}
```

This local artifact mirrors a production monitoring baseline: feature distribution statistics, constraints, and score distribution summaries. It is not an active SageMaker Model Monitor schedule unless deployed on AWS.
