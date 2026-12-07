#!/usr/bin/env python3

class CashRegister:
  def __init__(self, discount=0):
    self._discount = 0
    self.discount = discount
    self.total = 0
    self.items = []
    self.previous_transactions = []
    self._transaction_totals = []

  @property
  def discount(self):
    """Return the percentage discount configured for this register."""
    return self._discount

  @discount.setter
  def discount(self, value):
    """Accept only integer discounts from 0 through 100."""
    if isinstance(value, int) and not isinstance(value, bool) and 0 <= value <= 100:
      self._discount = value
    else:
      print("Not valid discount")

  def add_item(self, item, price, quantity=1):
    """Record an item purchase and add its extended price to the total."""
    transaction_total = price * quantity
    self.total += transaction_total
    self.items.extend([item] * quantity)
    self.previous_transactions.append({
      "item": item,
      "price": price,
      "quantity": quantity,
    })
    self._transaction_totals.append(transaction_total)

  def apply_discount(self):
    """Apply the configured percentage to the current total and purchases."""
    if self.discount == 0 or not self.previous_transactions:
      print("There is no discount to apply.")
      return

    multiplier = 1 - self.discount / 100
    self._transaction_totals = [amount * multiplier for amount in self._transaction_totals]
    self.total *= multiplier
    print(f"After the discount, the total comes to ${self.total:g}.")

  def void_last_transaction(self):
    """Remove the most recent purchase and reverse its contribution."""
    if not self.previous_transactions:
      print("There is no transaction to void.")
      return

    transaction = self.previous_transactions.pop()
    transaction_total = self._transaction_totals.pop()
    self.total -= transaction_total
    for _ in range(transaction["quantity"]):
      self.items.remove(transaction["item"])
