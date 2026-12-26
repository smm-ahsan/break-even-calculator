# Break-Even Calculator for Small Businesses and Cafes

A free break-even calculator command-line tool for small businesses, cafes, restaurants and freelancers. Enter your fixed costs, selling price and variable cost per unit, and it works out your contribution margin, break-even units and break-even revenue in seconds.

Knowing your break-even point tells you exactly how many coffees, meals, products or billable units you must sell each month before you start making a profit. It is one of the first numbers to check before opening a cafe, launching a product or setting your prices.

## What it does

- Calculates the **contribution per unit** (selling price minus variable cost) and the **contribution margin ratio** as a percentage.
- Calculates **break-even units**: fixed costs divided by contribution per unit, rounded up to whole units.
- Calculates **break-even revenue**: break-even units multiplied by the selling price.
- With `--target-profit`, shows how many units you need to sell to reach a profit goal, not just break even.
- With `--expected-units`, shows the **profit or loss** at your expected sales volume and your **margin of safety** percentage.
- Supports any currency code (EUR, PKR, GBP, USD and so on) with `--currency`.
- Validates inputs with clear error messages, for example if the price is not greater than the variable cost.

## Install

No dependencies. You only need Python 3.

```bash
git clone https://github.com/smm-ahsan/break-even-calculator.git
cd break-even-calculator
python3 break_even_calculator.py --help
```

## Usage

A small cafe with EUR 2,500 monthly fixed costs (rent, salaries, bills) sells a coffee for EUR 4.50. Each coffee costs EUR 1.80 in beans, milk, cup and card fees. How many coffees must it sell to break even, to make EUR 1,000 profit, and what happens at 1,200 coffees a month?

```bash
python3 break_even_calculator.py --fixed-costs 2500 --price 4.50 --variable-cost 1.80 --target-profit 1000 --expected-units 1200
```

Output:

```text
Break-even analysis
-------------------
Fixed costs:            EUR 2,500.00
Selling price per unit: EUR 4.50
Variable cost per unit: EUR 1.80
Contribution per unit:  EUR 2.70
Contribution margin:    60.0%
Break-even units:       926
Break-even revenue:     EUR 4,167.00
Units for EUR 1,000.00 profit: 1,297
At 1,200 units: Profit of EUR 740.00
Margin of safety:       22.8%
```

So the cafe must sell 926 coffees a month to cover its fixed costs, and 1,297 coffees to clear EUR 1,000 profit.

### Options

| Option | Required | Description |
| --- | --- | --- |
| `--fixed-costs` | Yes | Total fixed costs for the period, e.g. `2500` |
| `--price` | Yes | Selling price per unit, e.g. `4.50` |
| `--variable-cost` | Yes | Variable cost per unit, e.g. `1.80` |
| `--target-profit` | No | Target profit; shows units needed to reach it |
| `--currency` | No | Currency code printed with amounts, e.g. `EUR`, `PKR`, `GBP` (default `EUR`) |
| `--expected-units` | No | Expected sales volume; shows profit or loss and margin of safety |

### Example in PKR

```bash
python3 break_even_calculator.py --fixed-costs 300000 --price 450 --variable-cost 180 --currency PKR
```

## Features

- Break-even units and break-even revenue from three simple inputs.
- Contribution margin per unit and contribution margin ratio.
- Target profit planning: units needed for any profit goal.
- Profit or loss forecast and margin of safety at an expected volume.
- Any currency code, clear validation errors, no dependencies.
- Importable functions (`contribution_margin`, `break_even_units`, `profit_at_units`) for use in your own Python scripts.
- Unit tests included.

## Run the tests

```bash
python3 -m unittest test_break_even_calculator -v
```

## License

MIT. See [LICENSE](LICENSE).

Built by [SMM Ahsan](https://github.com/smm-ahsan), a social media marketing agency in Malta helping small businesses grow.
