"""A simple long-only, all-in/all-out backtesting engine."""

from __future__ import annotations

from dataclasses import dataclass

from trading_code.data import Bar


@dataclass(frozen=True)
class BacktestResult:
    initial_cash: float
    final_equity: float
    total_return: float
    max_drawdown: float
    trades: int


def run_backtest(
    bars: list[Bar],
    signals: list[bool],
    initial_cash: float = 100_000.0,
    fee_rate: float = 0.001,
) -> BacktestResult:
    """Execute each signal at the same bar's close price."""
    if len(bars) != len(signals):
        raise ValueError("bars and signals must have the same length")
    if not bars:
        raise ValueError("At least one bar is required")
    if initial_cash <= 0:
        raise ValueError("initial_cash must be positive")
    if not 0 <= fee_rate < 1:
        raise ValueError("fee_rate must be between 0 and 1")

    cash = initial_cash
    quantity = 0.0
    trades = 0
    peak = initial_cash
    max_drawdown = 0.0

    for bar, should_hold in zip(bars, signals):
        if should_hold and quantity == 0:
            quantity = cash / (bar.close * (1 + fee_rate))
            cash = 0.0
            trades += 1
        elif not should_hold and quantity > 0:
            cash = quantity * bar.close * (1 - fee_rate)
            quantity = 0.0
            trades += 1

        equity = cash + quantity * bar.close
        peak = max(peak, equity)
        max_drawdown = max(max_drawdown, (peak - equity) / peak)

    final_equity = cash + quantity * bars[-1].close * (1 - fee_rate)
    return BacktestResult(
        initial_cash=initial_cash,
        final_equity=final_equity,
        total_return=final_equity / initial_cash - 1,
        max_drawdown=max_drawdown,
        trades=trades,
    )

