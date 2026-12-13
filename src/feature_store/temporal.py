"""Shared event-time semantics for the demo and optional benchmarks."""
from __future__ import annotations

import numpy as np
import pandas as pd


def split_by_time(df: pd.DataFrame, validation_fraction: float, test_fraction: float):
    """Keep equal timestamps together. Take the nearest feasible row boundaries."""
    if not (0 < validation_fraction < 1 and 0 < test_fraction < 1 - validation_fraction):
        raise ValueError("Training, validation and test fractions must be positive.")
    ordered = df.sort_values("event_time", kind="stable").reset_index(drop=True)
    starts = np.flatnonzero(~ordered["event_time"].duplicated())[1:]
    if len(starts) < 2 or ordered["event_time"].isna().any():
        raise ValueError("Need at least three distinct event times and no missing times.")
    n = len(ordered)
    train_end = starts[:-1][np.argmin(abs(starts[:-1] - n * (1 - validation_fraction - test_fraction)))]
    rest = starts[starts > train_end]
    val_end = rest[np.argmin(abs(rest - n * (1 - test_fraction)))]
    return ordered.iloc[:train_end].copy(), ordered.iloc[train_end:val_end].copy(), ordered.iloc[val_end:].copy()


def prior_history(df: pd.DataFrame, entity: str, values: list[str] | None = None):
    """Return counts and sums strictly before each timestamp within a source and entity."""
    if not df["event_time"].is_monotonic_increasing:
        raise ValueError("History requires chronological event order.")
    keys = ["dataset_source", entity] if "dataset_source" in df else [entity]
    groups = df.groupby(keys, sort=False, dropna=False)
    first = ~df.duplicated(keys + ["event_time"])

    def before(block_values):
        # For timestamp ties, broadcast the history at the start of the block.
        return block_values.where(first).groupby([df[k] for k in keys], sort=False, dropna=False).ffill()

    counts = before(groups.cumcount()).astype("int64")
    sums = {}
    for column in values or []:
        running = groups[column].cumsum()
        prior = running.groupby([df[k] for k in keys], sort=False, dropna=False).shift(fill_value=0)
        sums[column] = before(prior)
    return counts, sums
