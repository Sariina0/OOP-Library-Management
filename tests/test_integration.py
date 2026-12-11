from decimal import Decimal

import pytest

from exceptions import LoanError, NotFoundError
from models.book import Book
from models.library import Library
from search import SearchEngine
from utils import total_price



def test_complete_library_workflow():
    library = Library()

    book1 = Book("Python", "John", Decimal("100.00"))
    book2 = Book("Django", "Alex", Decimal("150.00"))

    book1_id = library.add_book(book1)
    book2_id = library.add_book(book2)

    user_id = library.add_user("Sarina")

    search_engine = SearchEngine(library)
    results = search_engine("Python")

    assert book1_id in results

    library.lend_book(user_id, book1_id)

    assert book1_id in library.loans
    assert book1_id in library.users[user_id].borrowed_books

    received_book = library.receive_book(user_id, book1_id)

    assert received_book == book1
    assert book1_id not in library.loans
    assert book1_id not in library.users[user_id].borrowed_books

    assert total_price(book1, book2) == Decimal("250.00")

    assert len(library) == 2
    assert len(library.books) == 2
    assert len(library.users) == 1



def test_lend_nonexistent_book():
    library = Library()
    user_id = library.add_user("Sarina")

    with pytest.raises(NotFoundError):
        library.lend_book(user_id, 999)



def test_lend_to_nonexistent_user():
    library = Library()

    book = Book("Python", "John", Decimal("100.00"))
    book_id = library.add_book(book)

    with pytest.raises(NotFoundError):
        library.lend_book(999, book_id)



def test_lend_already_borrowed_book():
    library = Library()

    book = Book("Python", "John", Decimal("100.00"))
    book_id = library.add_book(book)

    user1_id = library.add_user("Sarina")
    user2_id = library.add_user("Alex")

    library.lend_book(user1_id, book_id)

    with pytest.raises(LoanError):
        library.lend_book(user2_id, book_id)



def test_remove_borrowed_book():
    library = Library()

    book = Book("Python", "John", Decimal("100.00"))
    book_id = library.add_book(book)

    user_id = library.add_user("Sarina")

    library.lend_book(user_id, book_id)

    with pytest.raises(LoanError):
        library.remove_book(book_id)



def test_receive_book_from_wrong_user():
    library = Library()

    book = Book("Python", "John", Decimal("100.00"))
    book_id = library.add_book(book)

    user1_id = library.add_user("Sarina")
    user2_id = library.add_user("Alex")

    library.lend_book(user1_id, book_id)

    with pytest.raises(LoanError):
        library.receive_book(user2_id, book_id)



def test_remove_user_with_borrowed_books():
    library = Library()

    book = Book("Python", "John", Decimal("100.00"))
    book_id = library.add_book(book)

    user_id = library.add_user("Sarina")

    library.lend_book(user_id, book_id)

    with pytest.raises(LoanError):
        library.remove_user(user_id)



def test_receive_book_not_borrowed():
    library = Library()

    book = Book("Python", "John", Decimal("100.00"))
    book_id = library.add_book(book)

    user_id = library.add_user("Sarina")

    with pytest.raises(LoanError):
        library.receive_book(user_id, book_id)



def test_search_after_adding_books():
    library = Library()

    book1 = Book("Python", "John", Decimal("100.00"))
    book2 = Book("Java", "Alex", Decimal("200.00"))

    book1_id = library.add_book(book1)
    library.add_book(book2)

    search_engine = SearchEngine(library)

    results = search_engine("Python")

    assert book1_id in results
    assert len(results) == 1



def test_total_price_after_adding_books():
    library = Library()

    book1 = Book("Python", "John", Decimal("100.00"))
    book2 = Book("Java", "Alex", Decimal("200.00"))

    library.add_book(book1)
    library.add_book(book2)

    result = total_price(*library.books.values())

    assert result == Decimal("300.00")