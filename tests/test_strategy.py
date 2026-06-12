import unittest

from trading_code.strategy import moving_average_signals


class MovingAverageSignalsTest(unittest.TestCase):
    def test_detects_uptrend_after_warmup(self) -> None:
        signals = moving_average_signals([1, 2, 3, 4, 5, 6], 2, 4)
        self.assertEqual(signals, [False, False, False, True, True, True])

    def test_rejects_invalid_windows(self) -> None:
        with self.assertRaises(ValueError):
            moving_average_signals([1, 2, 3], 3, 3)


if __name__ == "__main__":
    unittest.main()

