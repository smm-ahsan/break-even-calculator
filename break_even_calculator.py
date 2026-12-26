#!/usr/bin/env python3
"""Break-even calculator for small businesses, cafes and freelancers.

Calculates how many units you must sell to cover your fixed costs,
given a selling price and a variable cost per unit. Optionally works
out the units needed for a target profit, and the profit or loss (plus
margin of safety) at an expected sales volume.

Standard library only. No dependencies.
"""

import argparse
import math
import sys


def contribution_margin(price, variable_cost):
    """Return the contribution per unit: price minus variable cost."""
    return price - variable_cost


def break_even_units(fixed_costs, price, variable_cost):
    """Return whole units needed to cover fixed costs (rounded up)."""
    margin = contribution_margin(price, variable_cost)
    if margin <= 0:
        raise ValueError("price must be greater than variable cost")
    if fixed_costs < 0:
        raise ValueError("fixed costs must not be negative")
    return math.ceil(fixed_costs / margin)


def profit_at_units(units, fixed_costs, price, variable_cost):
    """Return profit (negative means loss) at a given sales volume."""
    return units * contribution_margin(price, variable_cost) - fixed_costs


def units_for_target_profit(fixed_costs, price, variable_cost, target_profit):
    """Return whole units needed to reach a target profit (rounded up)."""
    margin = contribution_margin(price, variable_cost)
    if margin <= 0:
        raise ValueError("price must be greater than variable cost")
    return math.ceil((fixed_costs + target_profit) / margin)


def margin_of_safety_percent(expected_units, break_even):
    """Return margin of safety as a percentage of expected units."""
    if expected_units <= 0:
        raise ValueError("expected units must be greater than zero")
    return (expected_units - break_even) / expected_units * 100


def format_money(amount, currency):
    """Format an amount with a currency code, e.g. 'EUR 1,250.00'."""
    return f"{currency} {amount:,.2f}"


def build_parser():
    parser = argparse.ArgumentParser(
        prog="break_even_calculator.py",
        description=(
            "Break-even calculator for small businesses, cafes and "
            "freelancers. Works out break-even units and revenue from "
            "fixed costs, selling price and variable cost per unit."
        ),
    )
    parser.add_argument(
        "--fixed-costs", type=float, required=True,
        help="total fixed costs for the period, e.g. 2500 (rent, salaries, bills)",
    )
    parser.add_argument(
        "--price", type=float, required=True,
        help="selling price per unit, e.g. 4.50",
    )
    parser.add_argument(
        "--variable-cost", type=float, required=True,
        help="variable cost per unit, e.g. 1.80 (ingredients, packaging, fees)",
    )
    parser.add_argument(
        "--target-profit", type=float, default=0,
        help="optional target profit; shows units needed to reach it (default 0)",
    )
    parser.add_argument(
        "--currency", default="EUR",
        help="currency code printed with amounts, e.g. EUR, PKR, GBP (default EUR)",
    )
    parser.add_argument(
        "--expected-units", type=int, default=None,
        help="optional expected sales volume; shows profit or loss and margin of safety",
    )
    return parser


def validate(args):
    """Return an error message string, or None if the inputs are valid."""
    if args.fixed_costs < 0:
        return "fixed costs must not be negative"
    if args.price < 0:
        return "price must not be negative"
    if args.variable_cost < 0:
        return "variable cost must not be negative"
    if args.price <= args.variable_cost:
        return (
            "price must be greater than variable cost, otherwise every "
            "sale loses money and break-even is impossible"
        )
    if args.target_profit < 0:
        return "target profit must not be negative"
    if args.expected_units is not None and args.expected_units < 0:
        return "expected units must not be negative"
    return None


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    error = validate(args)
    if error:
        parser.error(error)

    currency = args.currency.strip().upper() or "EUR"
    margin = contribution_margin(args.price, args.variable_cost)
    margin_ratio = margin / args.price * 100 if args.price else 0.0
    be_units = break_even_units(args.fixed_costs, args.price, args.variable_cost)
    be_revenue = be_units * args.price

    print("Break-even analysis")
    print("-------------------")
    print(f"Fixed costs:            {format_money(args.fixed_costs, currency)}")
    print(f"Selling price per unit: {format_money(args.price, currency)}")
    print(f"Variable cost per unit: {format_money(args.variable_cost, currency)}")
    print(f"Contribution per unit:  {format_money(margin, currency)}")
    print(f"Contribution margin:    {margin_ratio:.1f}%")
    print(f"Break-even units:       {be_units:,}")
    print(f"Break-even revenue:     {format_money(be_revenue, currency)}")

    if args.target_profit:
        target_units = units_for_target_profit(
            args.fixed_costs, args.price, args.variable_cost, args.target_profit
        )
        print(
            f"Units for {format_money(args.target_profit, currency)} profit: "
            f"{target_units:,}"
        )

    if args.expected_units is not None:
        profit = profit_at_units(
            args.expected_units, args.fixed_costs, args.price, args.variable_cost
        )
        label = "Profit" if profit >= 0 else "Loss"
        print(
            f"At {args.expected_units:,} units: {label} of "
            f"{format_money(abs(profit), currency)}"
        )
        if args.expected_units > 0:
            safety = margin_of_safety_percent(args.expected_units, be_units)
            print(f"Margin of safety:       {safety:.1f}%")

    return 0


if __name__ == "__main__":
    sys.exit(main())
