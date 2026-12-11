import pytest

from models import Book
from exceptions import ValidationError, NotFoundError, LoanError




def test_add_book(library, book):
    book_id = library.add_book(book)

    assert book_id == 1
    assert library.books[book_id] == book


def test_add_multiple_books(library):
    book1 = Book("Python", "John", 100)
    book2 = Book("Java", "Ali", 200)

    id1 = library.add_book(book1)
    id2 = library.add_book(book2)

    assert id1 == 1
    assert id2 == 2
    assert len(library) == 2


def test_add_invalid_book(library):
    with pytest.raises(ValidationError):
        library.add_book("Python")




def test_remove_book(library, book):
    book_id = library.add_book(book)

    result = library.remove_book(book_id)

    assert result == book
    assert book_id not in library.books
    assert len(library) == 0


def test_remove_nonexistent_book(library):
    with pytest.raises(NotFoundError):
        library.remove_book(999)


def test_remove_borrowed_book(library, book):
    book_id = library.add_book(book)
    user_id = library.add_user("Sarina")

    library.lend_book(user_id, book_id)

    with pytest.raises(LoanError):
        library.remove_book(book_id)



def test_add_user(library):
    user_id = library.add_user("Sarina")

    assert user_id == 1
    assert library.users[user_id].name == "Sarina"


def test_add_multiple_users(library):
    id1 = library.add_user("Sarina")
    id2 = library.add_user("Ali")

    assert id1 == 1
    assert id2 == 2
    assert len(library.users) == 2


def test_add_user_invalid_name(library):
    with pytest.raises(ValidationError):
        library.add_user("")



def test_remove_user(library):
    user_id = library.add_user("Sarina")

    result = library.remove_user(user_id)

    assert result.name == "Sarina"
    assert user_id not in library.users


def test_remove_nonexistent_user(library):
    with pytest.raises(NotFoundError):
        library.remove_user(999)


def test_remove_user_with_borrowed_book(library, book):
    user_id = library.add_user("Sarina")
    book_id = library.add_book(book)

    library.lend_book(user_id, book_id)

    with pytest.raises(LoanError):
        library.remove_user(user_id)



def test_lend_book(library, book):
    user_id = library.add_user("Sarina")
    book_id = library.add_book(book)

    library.lend_book(user_id, book_id)

    assert library.loans[book_id] == user_id
    assert book_id in library.users[user_id].borrowed_books


def test_lend_book_to_nonexistent_user(library, book):
    book_id = library.add_book(book)

    with pytest.raises(NotFoundError):
        library.lend_book(999, book_id)


def test_lend_nonexistent_book(library):
    user_id = library.add_user("Sarina")

    with pytest.raises(NotFoundError):
        library.lend_book(user_id, 999)


def test_lend_already_borrowed_book(library, book):
    user_id = library.add_user("Sarina")
    book_id = library.add_book(book)

    library.lend_book(user_id, book_id)

    with pytest.raises(LoanError):
        library.lend_book(user_id, book_id)



def test_receive_book(library, book):
    user_id = library.add_user("Sarina")
    book_id = library.add_book(book)

    library.lend_book(user_id, book_id)
    result = library.receive_book(user_id, book_id)

    assert result == book
    assert book_id not in library.loans
    assert book_id not in library.users[user_id].borrowed_books


def test_receive_book_from_nonexistent_user(library, book):
    book_id = library.add_book(book)

    with pytest.raises(NotFoundError):
        library.receive_book(999, book_id)


def test_receive_nonexistent_book(library):
    user_id = library.add_user("Sarina")

    with pytest.raises(NotFoundError):
        library.receive_book(user_id, 999)


def test_receive_not_borrowed_book(library, book):
    user_id = library.add_user("Sarina")
    book_id = library.add_book(book)

    with pytest.raises(LoanError):
        library.receive_book(user_id, book_id)


def test_receive_another_users_book(library, book):
    user1 = library.add_user("Sarina")
    user2 = library.add_user("Ali")
    book_id = library.add_book(book)

    library.lend_book(user1, book_id)

    with pytest.raises(LoanError):
        library.receive_book(user2, book_id)





def test_books_returns_copy(library, book):
    library.add_book(book)

    books = library.books
    books.clear()

    assert len(library.books) == 1


def test_users_returns_copy(library):
    library.add_user("Sarina")

    users = library.users
    users.clear()

    assert len(library.users) == 1


def test_loans_returns_copy(library, book):
    user_id = library.add_user("Sarina")
    book_id = library.add_book(book)

    library.lend_book(user_id, book_id)

    loans = library.loans
    loans.clear()

    assert len(library.loans) == 1




def test_library_length(library, book):
    assert len(library) == 0

    library.add_book(book)

    assert len(library) == 1



def test_show_empty_books(library, capsys):
    library.show_books()

    captured = capsys.readouterr()

    assert "The library is empty." in captured.out


def test_show_available_books(library, book, capsys):
    library.add_book(book)

    library.show_books()

    captured = capsys.readouterr()

    assert "Available" in captured.out
    assert "Python" in captured.out


def test_show_borrowed_books(library, book, capsys):
    user_id = library.add_user("Sarina")
    book_id = library.add_book(book)

    library.lend_book(user_id, book_id)
    library.show_books()

    captured = capsys.readouterr()

    assert "Borrowed" in captured.out


def test_show_multiple_books(library, capsys):
    book1 = Book("Python", "John", 100)
    book2 = Book("Java", "Ali", 200)

    library.add_book(book1)
    library.add_book(book2)

    library.show_books()

    captured = capsys.readouterr()

    assert "Python" in captured.out
    assert "Java" in captured.out



def test_show_empty_users(library, capsys):
    library.show_users()

    captured = capsys.readouterr()

    assert "No users registered." in captured.out


def test_show_users(library, capsys):
    library.add_user("Sarina")

    library.show_users()

    captured = capsys.readouterr()

    assert "Sarina" in captured.out


def test_show_multiple_users(library, capsys):
    library.add_user("Sarina")
    library.add_user("Ali")

    library.show_users()

    captured = capsys.readouterr()

    assert "Sarina" in captured.out
    assert "Ali" in captured.out