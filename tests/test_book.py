import pytest

from models import Book
from exceptions import ValidationError


def test_create_book():
    book = Book("Python", "John", 100)
    assert book.title == "Python"
    assert book.author == "John"


@pytest.mark.parametrize("price", [100, 200, 500, 1000])
def test_book_price(price):
    book = Book("Python", "John", price)
    assert book.price == price


@pytest.mark.parametrize("price", [-10, -1, -100])
def test_invalid_price(price):
    with pytest.raises(ValidationError):
        Book("Python", "John", price)


def test_empty_title():
    with pytest.raises(ValidationError):
        Book("", "John", 100)


def test_book_string():
    book = Book("Python", "John", 100)
    assert "Python" in str(book)


def test_book_equality():
    book1 = Book("Python", "John", 100)
    book2 = Book("Python", "John", 100)
    assert book1 == book2


def test_update_book_price():
    book = Book("Python", "John", 100)
    book.price = 200
    assert book.price == 200


def test_update_book_invalid_price():
    book = Book("Python", "John", 100)
    with pytest.raises(ValidationError):
        book.price = -50


def test_book_repr():
    book = Book("Python", "John", 100)
    result = repr(book)
    assert "Book" in result
    assert "Python" in result
    assert "John" in result


def test_book_length():
    book = Book("Python", "John", 100)
    assert len(book) == 6


def test_book_float():
    book = Book("Python", "John", 100)
    assert float(book) == 100.0


def test_book_hash():
    book1 = Book("Python", "John", 100)
    book2 = Book("Python", "John", 200)
    assert hash(book1) == hash(book2)


def test_book_case_insensitive_equality():
    book1 = Book("Python", "John", 100)
    book2 = Book("PYTHON", "JOHN", 200)
    assert book1 == book2


def test_book_not_equal_to_string():
    book = Book("Python", "John", 100)
    assert book != "Python"


def test_book_to_dict():
    book = Book("Python", "John", 100)
    result = book.to_dict()

    assert result == {
        "title": "Python",
        "author": "John",
        "price": book.price,
    }


def test_book_to_dict_returns_copy():
    book = Book("Python", "John", 100)
    result = book.to_dict()
    result["title"] = "Java"

    assert book.title == "Python"


def test_book_from_dict():
    data = {
        "title": "Python",
        "author": "John",
        "price": 100,
    }

    book = Book.from_dict(data)

    assert book.title == "Python"
    assert book.author == "John"
    assert book.price == 100


@pytest.mark.parametrize("data", [None, "Python", 100, ["Python", "John", 100]])
def test_book_from_dict_invalid_data(data):
    with pytest.raises(ValidationError):
        Book.from_dict(data)


@pytest.mark.parametrize(
    "data",
    [
        {"author": "John", "price": 100},
        {"title": "Python", "price": 100},
        {"title": "Python", "author": "John"},
    ],
)
def test_book_from_dict_missing_field(data):
    with pytest.raises(ValidationError, match="Missing field"):
        Book.from_dict(data)


def test_apply_discount():
    book = Book("Python", "John", 100)
    book.apply_discount(20)
    assert book.price == 80


def test_apply_full_discount():
    book = Book("Python", "John", 100)
    book.apply_discount(100)
    assert book.price == 0


def test_apply_invalid_discount():
    book = Book("Python", "John", 100)

    with pytest.raises(ValidationError):
        book.apply_discount(150)