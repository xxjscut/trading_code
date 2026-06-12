"""Quantitative trading research tools."""

from trading_code.backtest import BacktestResult, run_backtest
from trading_code.strategy import moving_average_signals

__all__ = ["BacktestResult", "moving_average_signals", "run_backtest"]

