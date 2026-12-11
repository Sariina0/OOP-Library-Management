from decimal import Decimal

from models.book import Book
from exceptions import ValidationError


def total_price(*books):
    total = Decimal("0.00")

    for book in books:
        if not isinstance(book, Book):
            raise ValidationError("All items must be Book objects.")

        total += book.price

    return total