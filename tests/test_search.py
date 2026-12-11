import pytest

from search import SearchEngine
from exceptions import ValidationError


def test_search_book(library, book):
    library.add_book(book)

    engine = SearchEngine(library)
    results = engine("Python")

    assert len(results) == 1
    assert book in results.values()


def test_search_by_author(library):
    from models import Book

    book = Book("Python", "John", 100)
    library.add_book(book)

    engine = SearchEngine(library)
    results = engine("John")

    assert len(results) == 1
    assert book in results.values()


def test_search_not_found(library, book):
    library.add_book(book)

    engine = SearchEngine(library)
    results = engine("Java")

    assert len(results) == 0


@pytest.mark.parametrize(
    "keyword",
    ["python", "PYTHON", "PyThOn"]
)
def test_search_case_insensitive(library, book, keyword):
    library.add_book(book)

    engine = SearchEngine(library)
    results = engine(keyword)

    assert len(results) == 1
    assert book in results.values()


@pytest.mark.parametrize(
    "keyword",
    ["", "   "]
)
def test_search_invalid_keyword(library, keyword):
    engine = SearchEngine(library)

    with pytest.raises(ValidationError):
        engine(keyword)