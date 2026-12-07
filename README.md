# Cash Register

A small Python cash-register model for recording purchases, applying percentage
discounts, and voiding the most recent transaction.

## Requirements

Install the Python dependencies from the included Pipfile:

```sh
pipenv install
```

Run the test suite with:

```sh
pipenv run pytest
```

## Usage

```python
from lib.cash_register import CashRegister

register = CashRegister(discount=20)
register.add_item("notebook", 5.00, quantity=2)
register.apply_discount()

print(register.total)  # 8.0
print(register.items)  # ['notebook', 'notebook']
print(register.previous_transactions)
# [{'item': 'notebook', 'price': 5.0, 'quantity': 2}]

register.void_last_transaction()
print(register.total)  # 0.0
```

`discount` defaults to `0` and must be an integer from `0` through `100`. An
invalid value prints `Not valid discount` and leaves the current discount
unchanged. Purchases are recorded in `previous_transactions`; voiding removes
the latest purchase and updates both `total` and `items`. Applying a discount
with no valid discount or no purchases prints `There is no discount to apply.`

This project is a Python model rather than a graphical application, so the
usage example above is the most accurate demonstration of its behavior.
