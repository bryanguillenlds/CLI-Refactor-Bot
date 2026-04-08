"""Customer order processing module.

Processes customer records, calculates order totals with tax and discounts,
and exports active customer summaries to JSON.
"""

import json
from typing import Any

TAX_RATE = 0.08
BULK_DISCOUNT_THRESHOLD = 100.00
BULK_DISCOUNT_RATE = 0.10


def calculate_order_total(prices: list[float]) -> float:
    """Calculate the total cost of an order, applying tax and bulk discount.

    Each item with a positive price is taxed. If the taxed subtotal exceeds
    the bulk discount threshold, a percentage discount is applied.

    Args:
        prices: A list of item prices. Negative values are ignored.

    Returns:
        The final total after tax and any applicable discount.
    """
    taxed_subtotal = sum(
        price * (1 + TAX_RATE)
        for price in prices
        if price > 0
    )

    if taxed_subtotal > BULK_DISCOUNT_THRESHOLD:
        taxed_subtotal *= (1 - BULK_DISCOUNT_RATE)

    return round(taxed_subtotal, 2)


def build_customer_summary(customer: dict[str, Any]) -> dict[str, Any]:
    """Build a summary dict for a single customer.

    Args:
        customer: A customer record with keys 'first_name', 'last_name',
                  'email', and 'orders'.

    Returns:
        A dict with 'name', 'email', and 'total' keys.
    """
    full_name = f"{customer['first_name']} {customer['last_name']}"
    return {
        "name": full_name,
        "email": customer["email"],
        "total": calculate_order_total(customer["orders"]),
    }


def process_active_customers(
    customers: list[dict[str, Any]], output_path: str = "output.json"
) -> list[dict[str, Any]]:
    """Filter active customers, build summaries, and export to JSON.

    A customer is considered active if their 'is_active' flag is True
    and their 'status' is not 'inactive'.

    Args:
        customers: List of customer records.
        output_path: File path for the JSON export.

    Returns:
        A list of summary dicts for all active customers.
    """
    summaries = [
        build_customer_summary(customer)
        for customer in customers
        if customer["is_active"] and customer["status"] != "inactive"
    ]

    with open(output_path, "w") as output_file:
        json.dump(summaries, output_file, indent=2)

    return summaries


if __name__ == "__main__":
    customers = [
        {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@test.com",
            "is_active": True,
            "status": "active",
            "orders": [10, 20, -5, 30],
        },
        {
            "first_name": "Jane",
            "last_name": "Smith",
            "email": "jane@test.com",
            "is_active": False,
            "status": "inactive",
            "orders": [50, 60],
        },
        {
            "first_name": "Bob",
            "last_name": "Wilson",
            "email": "bob@test.com",
            "is_active": True,
            "status": "active",
            "orders": [200, 150],
        },
    ]

    results = process_active_customers(customers)
    print(results)
