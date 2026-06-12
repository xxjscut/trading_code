"""Trading strategies."""

from __future__ import annotations

from collections import deque
from collections.abc import Iterable


def moving_average_signals(
    prices: Iterable[float], fast_window: int = 5, slow_window: int = 20
) -> list[bool]:
    """Return True when the fast moving average is above the slow average."""
    if fast_window <= 0 or slow_window <= 0:
        raise ValueError("Moving-average windows must be positive")
    if fast_window >= slow_window:
        raise ValueError("fast_window must be smaller than slow_window")

    fast_values: deque[float] = deque()
    slow_values: deque[float] = deque()
    fast_sum = 0.0
    slow_sum = 0.0
    signals: list[bool] = []

    for price in prices:
        fast_values.append(price)
        slow_values.append(price)
        fast_sum += price
        slow_sum += price

        if len(fast_values) > fast_window:
            fast_sum -= fast_values.popleft()
        if len(slow_values) > slow_window:
            slow_sum -= slow_values.popleft()

        ready = len(slow_values) == slow_window
        signals.append(
            ready
            and fast_sum / len(fast_values) > slow_sum / len(slow_values)
        )
    return signals

