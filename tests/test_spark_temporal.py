import pytest


def test_spark_excludes_post_transfer_balances_and_preserves_steps():
    pytest.importorskip("pyspark")
    from pyspark.sql import SparkSession
    from scripts.pyspark_batch_scoring_benchmark import add_features, build_pipeline, temporal_split

    spark = SparkSession.builder.master("local[1]").appName("temporal-test").getOrCreate()
    try:
        raw = spark.createDataFrame(
            [(step, "TRANSFER", float(i + 1), 20.0, 5.0, i % 2) for step in [1, 2, 3, 4] for i in range(6)],
            ["step", "type", "amount", "oldbalanceOrg", "oldbalanceDest", "isFraud"],
        )
        features = add_features(raw)
        train, val, test, _, _ = temporal_split(features)
        train_steps, val_steps, test_steps = [
            {row.step for row in split.select("step").collect()} for split in [train, val, test]
        ]
        assert max(train_steps) < min(val_steps) <= max(val_steps) < min(test_steps)
        inputs = set(build_pipeline().getStages()[-2].getInputCols())
        assert inputs <= set(features.columns) | {"type_vec"}
        assert not inputs.intersection({"label", "newbalanceOrig", "newbalanceDest", "orig_delta", "dest_delta"})
    finally:
        spark.stop()
