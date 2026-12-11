import pytest

from models import User, Book
from exceptions import ValidationError, LoanError



def test_create_user():
    user = User(1001, "Sarina")

    assert user.name == "Sarina"
    assert user.user_id == 1001



@pytest.mark.parametrize(
    "name",
    ["Sarina", "Ali", "Reza", "Sara"]
)
def test_valid_user_names(name):
    user = User(1001, name)

    assert user.name == name



@pytest.mark.parametrize(
    "name",
    ["", "   "]
)
def test_invalid_user_names(name):
    with pytest.raises(ValidationError):
        User(1001, name)



@pytest.mark.parametrize(
    "user_id",
    [-1, 0]
)
def test_invalid_user_id(user_id):
    with pytest.raises(ValidationError):
        User(user_id, "Sarina")


def test_user_equality():
    user1 = User(1001, "Sarina")
    user2 = User(1001, "Sarina")

    assert user1 == user2



def test_user_string():
    user = User(1001, "Sarina")

    assert "Sarina" in str(user)
    assert "1001" in str(user)
    assert "0" in str(user)



def test_user_repr():
    user = User(1001, "Sarina")

    result = repr(user)

    assert "User" in result
    assert "1001" in result
    assert "Sarina" in result


def test_user_length():
    user = User(1001, "Sarina")

    assert len(user) == 0



def test_user_hash():
    user1 = User(1001, "Sarina")
    user2 = User(1001, "Ali")

    assert hash(user1) == hash(user2)



def test_add_borrowed_book():
    user = User(1001, "Sarina")
    book = Book("Python", "John", 100)

    user._add_borrowed_book(1, book)

    assert len(user) == 1
    assert user.borrowed_books[1] == book


def test_add_invalid_borrowed_book():
    user = User(1001, "Sarina")

    with pytest.raises(ValidationError):
        user._add_borrowed_book(1, "Python")


def test_add_duplicate_borrowed_book():
    user = User(1001, "Sarina")
    book = Book("Python", "John", 100)

    user._add_borrowed_book(1, book)

    with pytest.raises(LoanError):
        user._add_borrowed_book(1, book)


def test_remove_borrowed_book():
    user = User(1001, "Sarina")
    book = Book("Python", "John", 100)

    user._add_borrowed_book(1, book)
    result = user._remove_borrowed_book(1)

    assert result == book
    assert len(user) == 0



def test_remove_nonexistent_borrowed_book():
    user = User(1001, "Sarina")

    with pytest.raises(LoanError):
        user._remove_borrowed_book(1)



def test_borrowed_books_returns_copy():
    user = User(1001, "Sarina")
    book = Book("Python", "John", 100)

    user._add_borrowed_book(1, book)

    books = user.borrowed_books
    books.clear()

    assert len(user.borrowed_books) == 1



def test_user_to_dict():
    user = User(1001, "Sarina")

    assert user.to_dict() == {
        "user_id": 1001,
        "name": "Sarina",
    }



def test_user_from_dict():
    data = {
        "user_id": 1001,
        "name": "Sarina",
    }

    user = User.from_dict(data)

    assert user.user_id == 1001
    assert user.name == "Sarina"


@pytest.mark.parametrize(
    "data",
    [None, "Sarina", 100, ["Sarina", 1001]]
)
def test_user_from_dict_invalid_data(data):
    with pytest.raises(ValidationError):
        User.from_dict(data)



@pytest.mark.parametrize(
    "data",
    [
        {"name": "Sarina"},
        {"user_id": 1001},
    ]
)
def test_user_from_dict_missing_field(data):
    with pytest.raises(ValidationError, match="Missing field"):
        User.from_dict(data)



def test_user_not_equal_to_string():
    user = User(1001, "Sarina")

    assert user != "Sarina"