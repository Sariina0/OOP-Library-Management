from collections.abc import Mapping

from exceptions import LoanError, ValidationError
from validation.validators import parse_id, validate_name

from models.book import Book


class User:

    def __init__(self, user_id, name):
        self._user_id = parse_id(user_id)
        self._name = validate_name(name, "Name")
        self._borrowed_books = {}

    @property
    def user_id(self):
        return self._user_id

    @property
    def name(self):
        return self._name

    @property
    def borrowed_books(self):
        return self._borrowed_books.copy()

    def __str__(self):
        return (
            f"User ID: {self.user_id} - "
            f"Name: {self.name} - "
            f"Borrowed books: {len(self)}"
        )

    def __repr__(self):
        return (
            f"User(user_id={self.user_id!r}, "
            f"name={self.name!r})"
        )

    def __len__(self):
        return len(self._borrowed_books)

    def __eq__(self, other):
        if not isinstance(other, User):
            return NotImplemented

        return self.user_id == other.user_id

    def __hash__(self):
        return hash(self.user_id)

    def _add_borrowed_book(self, book_id, book):
        book_id = parse_id(book_id)

        if not isinstance(book, Book):
            raise ValidationError("Book must be a Book object.")

        if book_id in self._borrowed_books:
            raise LoanError("This book is already in the user's loan list.")

        self._borrowed_books[book_id] = book

    def _remove_borrowed_book(self, book_id):
        book_id = parse_id(book_id)

        if book_id not in self._borrowed_books:
            raise LoanError("This book is not in the user's loan list.")

        return self._borrowed_books.pop(book_id)

    def to_dict(self):
        return {
            "user_id": self.user_id,
            "name": self.name,
        }

    @classmethod
    def from_dict(cls, data):
        if not isinstance(data, Mapping):
            raise ValidationError("User data must be a mapping.")

        try:
            return cls(
                data["user_id"],
                data["name"]
            )
        except KeyError as error:
            field = error.args[0]
            raise ValidationError(
                f"Missing field: {field}."
            ) from None