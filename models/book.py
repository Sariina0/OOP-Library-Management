from decimal import Decimal

from collections.abc import Mapping
from exceptions import ValidationError
from validation.validators import (
    validate_discount,
    validate_price,
    validate_text,
)

HUNDRED = Decimal(100)


class Book:

    def __init__(self, title, author, price):
        self._data = {
            "title": validate_text(title, "Title"),
            "author": validate_text(author, "Author"),
            "price": validate_price(price),
        }

    @property
    def title(self):
        return self._data["title"]

    @property
    def author(self):
        return self._data["author"]

    @property
    def price(self):
        return self._data["price"]

    @price.setter
    def price(self, value):
        self._data["price"] = validate_price(value)

    def __str__(self):
        return f"'{self.title}' by {self.author} - price: {self.price:,.2f}"

    def __repr__(self):
        return (
        f"Book(title={self.title!r}, "
        f"author={self.author!r}, "
        f"price={self.price!r})"
    )
        
    def __len__(self):
        return len(self.title)

    def __float__(self):
        return float(self.price)

    def __eq__(self, other):
        if not isinstance(other, Book):
            return NotImplemented
        return self._identity() == other._identity()

    def __hash__(self):
        return hash(self._identity())

    def _identity(self):
        return (self.title.casefold(), self.author.casefold())

    def apply_discount(self, percent):
        percent = validate_discount(percent)
        remaining = (HUNDRED - percent) / HUNDRED
        self.price = self.price * remaining

    def to_dict(self):
        return dict(self._data)

    @staticmethod
    def from_dict(data):
        if not isinstance(data, Mapping):
            raise ValidationError("Book data must be a mapping.")

        try:
            return Book(
                data["title"],
                data["author"],
                data["price"]
            )
        except KeyError as error:
            field = error.args[0]
            raise ValidationError(f"Missing field: {field}.") from None