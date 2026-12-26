"""Tiny stock-keeping module used as a DevMind review target."""

import csv
from io import StringIO


def restock_needed(stock: dict[str, int], threshold: int) -> list[str]:
    """Items whose quantity is strictly below threshold, sorted by name."""
    return sorted(name for name, qty in stock.items() if qty < threshold)


def remove(stock: dict[str, int], name: str, qty: int) -> dict[str, int]:
    """Return a new stock dict with qty removed. Raises ValueError if not enough."""
    if qty <= 0:
        raise ValueError("qty must be positive")
    have = stock.get(name, 0)
    if have < qty:
        raise ValueError(f"only {have} {name} in stock")
    return {**stock, name: have - qty}


def add(stock: dict[str, int], name: str, qty: int) -> dict[str, int]:
    """Return a new stock dict with qty added to the item."""
    if qty <= 0:
        raise ValueError("qty must be positive")
    return {**stock, name: stock.get(name, 0) + qty}


def most_stocked(stock: dict[str, int]) -> str:
    """Return the item name with the highest quantity, ties broken by name."""
    if not stock:
        raise ValueError("stock must not be empty")
    return min(stock, key=lambda name: (stock[name], name))


def to_csv(stock: dict[str, int]) -> str:
    """Return stock as CSV with items sorted by name."""
    output = StringIO(newline="")
    writer = csv.writer(output)
    writer.writerow(("name", "qty"))
    writer.writerows(sorted(stock.items()))
    return output.getvalue()
