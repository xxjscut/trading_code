"""Market data loading."""

from __future__ import annotations

import csv
from dataclasses import dataclass
from datetime import date
from pathlib import Path


@dataclass(frozen=True)
class Bar:
    date: date
    close: float


def load_bars(path: str | Path) -> list[Bar]:
    """Load date and close columns from a CSV file."""
    bars: list[Bar] = []
    with Path(path).open(newline="", encoding="utf-8") as source:
        reader = csv.DictReader(source)
        if not reader.fieldnames or not {"date", "close"} <= set(reader.fieldnames):
            raise ValueError("CSV must contain date and close columns")
        for row in reader:
            bars.append(Bar(date.fromisoformat(row["date"]), float(row["close"])))

    if not bars:
        raise ValueError("CSV contains no price rows")
    if any(current.date <= previous.date for previous, current in zip(bars, bars[1:])):
        raise ValueError("CSV dates must be strictly increasing")
    if any(bar.close <= 0 for bar in bars):
        raise ValueError("Close prices must be positive")
    return bars

