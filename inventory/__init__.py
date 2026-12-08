"""Tiny stock-keeping module used as a DevMind review target."""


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


def multiply(a: int, b: int) -> int:
    """Return the product of a and b."""
    return a * b
