"""Unit tests for break_even_calculator."""

import unittest

from break_even_calculator import (
    break_even_units,
    contribution_margin,
    format_money,
    main,
    margin_of_safety_percent,
    profit_at_units,
    units_for_target_profit,
)


class TestContributionMargin(unittest.TestCase):
    def test_basic_margin(self):
        self.assertAlmostEqual(contribution_margin(4.50, 1.80), 2.70)

    def test_zero_margin(self):
        self.assertEqual(contribution_margin(10, 10), 0)


class TestBreakEvenUnits(unittest.TestCase):
    def test_exact_division(self):
        # 1000 fixed, margin 5 per unit -> exactly 200 units.
        self.assertEqual(break_even_units(1000, 10, 5), 200)

    def test_rounds_up(self):
        # 2500 / 2.70 = 925.92... -> 926 whole units.
        self.assertEqual(break_even_units(2500, 4.50, 1.80), 926)

    def test_zero_fixed_costs(self):
        self.assertEqual(break_even_units(0, 10, 5), 0)

    def test_price_not_above_variable_cost_raises(self):
        with self.assertRaises(ValueError):
            break_even_units(1000, 5, 5)
        with self.assertRaises(ValueError):
            break_even_units(1000, 4, 5)

    def test_negative_fixed_costs_raises(self):
        with self.assertRaises(ValueError):
            break_even_units(-100, 10, 5)


class TestProfitAtUnits(unittest.TestCase):
    def test_profit_above_break_even(self):
        # 1200 units * 2.70 margin - 2500 fixed = 740 profit.
        self.assertAlmostEqual(profit_at_units(1200, 2500, 4.50, 1.80), 740.0)

    def test_loss_below_break_even(self):
        # 500 units * 5 margin - 1000 fixed = 1500 profit is wrong case;
        # use 100 units: 500 - 1000 = -500 loss.
        self.assertEqual(profit_at_units(100, 1000, 10, 5), -500)

    def test_zero_at_break_even(self):
        self.assertEqual(profit_at_units(200, 1000, 10, 5), 0)


class TestTargetProfitAndSafety(unittest.TestCase):
    def test_units_for_target_profit(self):
        # (2500 + 1000) / 2.70 = 1296.29... -> 1297 units.
        self.assertEqual(units_for_target_profit(2500, 4.50, 1.80, 1000), 1297)

    def test_margin_of_safety(self):
        # (1200 - 926) / 1200 = 22.833...%
        self.assertAlmostEqual(
            margin_of_safety_percent(1200, 926), 22.8333, places=3
        )

    def test_margin_of_safety_negative_below_break_even(self):
        self.assertLess(margin_of_safety_percent(500, 926), 0)


class TestFormattingAndCli(unittest.TestCase):
    def test_format_money(self):
        self.assertEqual(format_money(4167, "EUR"), "EUR 4,167.00")
        self.assertEqual(format_money(99.5, "PKR"), "PKR 99.50")

    def test_cli_runs(self):
        rc = main([
            "--fixed-costs", "2500",
            "--price", "4.50",
            "--variable-cost", "1.80",
        ])
        self.assertEqual(rc, 0)

    def test_cli_rejects_price_below_variable_cost(self):
        with self.assertRaises(SystemExit):
            main([
                "--fixed-costs", "2500",
                "--price", "1.00",
                "--variable-cost", "1.80",
            ])

    def test_cli_rejects_negative_costs(self):
        with self.assertRaises(SystemExit):
            main([
                "--fixed-costs", "-100",
                "--price", "4.50",
                "--variable-cost", "1.80",
            ])


if __name__ == "__main__":
    unittest.main()
