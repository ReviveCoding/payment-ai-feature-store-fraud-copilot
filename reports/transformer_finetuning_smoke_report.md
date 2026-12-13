# Transformer / NLP Routing Smoke Report

This report addresses the JD signal around NLP, LLMs, Transformers, and fine-tuning while keeping the core project centered on payment fraud-risk feature stores.

```json
{
  "status": "PASS",
  "mode": "tfidf_logistic_fallback",
  "transformers_available": false,
  "label": "issue",
  "rows": 120,
  "classes": [
    "account access",
    "fraud alert",
    "incorrect fee",
    "transfer delay",
    "unauthorized transaction"
  ],
  "accuracy": 1.0,
  "macro_f1": 1.0,
  "train_time_sec": 0.00453694400130189,
  "claim_boundary": "This is an offline NLP routing smoke test. It is not a production LLM/fine-tuning run. If transformers/local model weights are available, this module can be extended to DistilBERT/MiniLM fine-tuning."
}
```

## Interpretation

The default run is offline-safe. If the `transformers` package and local model weights are available, this module can be extended to DistilBERT/MiniLM-style fine-tuning for complaint issue or risk routing. Without local model weights, the project runs a TF-IDF logistic fallback and explicitly avoids claiming real Transformer fine-tuning.
