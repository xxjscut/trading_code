"""Command-line interface."""

from __future__ import annotations

import argparse

from trading_code.backtest import run_backtest
from trading_code.data import load_bars
from trading_code.strategy import moving_average_signals


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run a moving-average backtest")
    parser.add_argument("--csv", required=True, help="CSV file with date and close columns")
    parser.add_argument("--fast", type=int, default=5, help="Fast MA window")
    parser.add_argument("--slow", type=int, default=20, help="Slow MA window")
    parser.add_argument("--cash", type=float, default=100_000.0, help="Initial cash")
    parser.add_argument("--fee", type=float, default=0.001, help="Fee rate per trade")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    bars = load_bars(args.csv)
    signals = moving_average_signals(
        (bar.close for bar in bars), args.fast, args.slow
    )
    result = run_backtest(bars, signals, args.cash, args.fee)

    print(f"Initial cash: {result.initial_cash:,.2f}")
    print(f"Final equity: {result.final_equity:,.2f}")
    print(f"Total return: {result.total_return:.2%}")
    print(f"Max drawdown: {result.max_drawdown:.2%}")
    print(f"Executed orders: {result.trades}")


if __name__ == "__main__":
    main()

