# Data Quality and Backfill Idempotence Report

## Data quality baseline

```json
{
  "status": "PASS",
  "rows": {
    "events": 2500,
    "features": 2500
  },
  "null_rates": {
    "events": {
      "event_id": 0.0,
      "event_time": 0.0,
      "account_id_hash": 0.0,
      "amount": 0.0,
      "risk_label": 0.0,
      "dataset_source": 0.0
    },
    "features": {
      "event_id": 0.0,
      "event_time": 0.0,
      "account_id_hash": 0.0,
      "amount": 0.0,
      "rule_risk_prior": 0.0,
      "txn_count_prior": 0.0,
      "failed_txn_rate_prior": 0.0,
      "amount_zscore_account": 0.0
    }
  },
  "duplicate_rates": {
    "events": 0.0,
    "features": 0.0
  },
  "amount_stats": {
    "min": 25.6,
    "p50": 781.86,
    "p95": 5198.355499999984,
    "max": 47278.71,
    "non_positive_rate": 0.0
  },
  "source_counts": {
    "events": {
      "paysim_style_sample": 1378,
      "baf_style_sample": 1122
    },
    "features": {
      "paysim_style_sample": 1378,
      "baf_style_sample": 1122
    }
  },
  "deterministic_feature_hash": "e250359a0991a5a586e90134e4230062af45c2f29359df58acb3cd378f84f87b",
  "checks": {
    "required_event_columns_present": true,
    "required_feature_columns_present": true,
    "event_duplicate_rate_ok": true,
    "feature_duplicate_rate_ok": true,
    "event_null_rate_ok": true,
    "feature_null_rate_ok": true,
    "amount_values_positive": true,
    "dataset_sources_present": true,
    "feature_sources_present": true
  }
}
```

## Backfill idempotence

```json
{
  "status": "PASS",
  "first_rows": 2500,
  "second_rows": 2500,
  "first_hash": "71de5f5f15b38d0b043242672a94ff34e740179cf2a7d58afcef1f38a54434b5",
  "second_hash": "71de5f5f15b38d0b043242672a94ff34e740179cf2a7d58afcef1f38a54434b5",
  "rule": "A deterministic rerun over the same inputs should produce identical feature hashes and row counts."
}
```

## Interpretation

This report hardens the feature pipeline beyond simple row-count checks. It verifies required columns, null rates, duplicate event IDs, amount sanity, source coverage, and deterministic feature hashes for repeatable batch backfills.
