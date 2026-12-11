from decimal import Decimal

import pytest

from models import Book
from utils import total_price
from exceptions import ValidationError


@pytest.mark.parametrize(
    "prices, expected",
    [
        ([100, 100], Decimal("200.00")),
        ([100, 200, 300], Decimal("600.00")),
        ([50], Decimal("50.00")),
        ([10.50, 20.25], Decimal("30.75")),
    ]
)
def test_total_price(prices, expected):
    books = [
        Book(f"Book {index}", "Author", price)
        for index, price in enumerate(prices)
    ]

    result = total_price(*books)

    assert result == expected


def test_total_price_zero():
    result = total_price()

    assert result == Decimal("0.00")


def test_total_price_invalid_item():
    with pytest.raises(
        ValidationError,
        match="All items must be Book objects."
    ):
        total_price("Python")