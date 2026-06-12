import unittest
from datetime import date, timedelta

from trading_code.backtest import run_backtest
from trading_code.data import Bar


class BacktestTest(unittest.TestCase):
    def test_profitable_long_trade_without_fees(self) -> None:
        start = date(2026, 1, 1)
        bars = [
            Bar(start + timedelta(days=index), price)
            for index, price in enumerate([10.0, 11.0, 12.0])
        ]
        result = run_backtest(bars, [False, True, False], 1_000.0, 0.0)

        self.assertAlmostEqual(result.final_equity, 1_000.0 * 12.0 / 11.0)
        self.assertEqual(result.trades, 2)


if __name__ == "__main__":
    unittest.main()

