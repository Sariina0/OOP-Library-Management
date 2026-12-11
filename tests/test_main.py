from decimal import Decimal

import pytest

import main as app
from exceptions import LibraryError, NotFoundError
from models import Book, Library
from search import SearchEngine


@pytest.fixture
def context():
    library = Library()

    return {
        "library": library,
        "search": SearchEngine(library),
        "user_id": None,
    }


@pytest.fixture
def sample_book():
    return Book("Python", "John", Decimal("100.00"))


@pytest.fixture
def populated_context(context, sample_book):
    book_id = context["library"].add_book(sample_book)
    user_id = context["library"].add_user("Sarina")

    return context, book_id, user_id




def test_read_number_valid(monkeypatch):
    monkeypatch.setattr(
        "builtins.input",
        lambda _: "125.50"
    )

    result = app.read_number("Price: ")

    assert result == Decimal("125.50")


def test_read_number_invalid_then_valid(monkeypatch, capsys):
    inputs = iter(["abc", "100"])

    monkeypatch.setattr(
        "builtins.input",
        lambda _: next(inputs)
    )

    result = app.read_number("Price: ")

    assert result == Decimal("100")
    assert "Please enter a valid number." in capsys.readouterr().out



def test_read_id_valid(monkeypatch):
    monkeypatch.setattr(
        "builtins.input",
        lambda _: "10"
    )

    assert app.read_id() == 10


def test_read_id_invalid_then_valid(monkeypatch, capsys):
    inputs = iter(["invalid", "5"])

    monkeypatch.setattr(
        "builtins.input",
        lambda _: next(inputs)
    )

    result = app.read_id()

    assert result == 5
    assert capsys.readouterr().out




def test_read_book(monkeypatch):
    inputs = iter(["Python", "John", "100"])

    monkeypatch.setattr(
        "builtins.input",
        lambda _: next(inputs)
    )

    book = app.read_book()

    assert book.title == "Python"
    assert book.author == "John"
    assert book.price == Decimal("100")



def test_get_active_user_success(populated_context):
    context, _, user_id = populated_context
    context["user_id"] = user_id

    user = app.get_active_user(context)

    assert user.name == "Sarina"


def test_get_active_user_without_selection(context):
    with pytest.raises(LibraryError):
        app.get_active_user(context)


def test_get_active_user_not_found(context):
    context["user_id"] = 999

    with pytest.raises(NotFoundError):
        app.get_active_user(context)



def test_add_book(monkeypatch, context, sample_book, capsys):
    monkeypatch.setattr(
        app,
        "read_book",
        lambda: sample_book
    )

    app.add_book(context)

    assert len(context["library"].books) == 1
    assert "Book added with ID" in capsys.readouterr().out



def test_add_user(monkeypatch, context, capsys):
    monkeypatch.setattr(
        "builtins.input",
        lambda _: "Sarina"
    )

    app.add_user(context)

    assert context["user_id"] is not None
    assert context["library"].users[context["user_id"]].name == "Sarina"
    assert "User registered" in capsys.readouterr().out




def test_select_user_success(monkeypatch, context, capsys):
    user_id = context["library"].add_user("Sarina")

    monkeypatch.setattr(
        app,
        "read_id",
        lambda _: user_id
    )

    app.select_user(context)

    assert context["user_id"] == user_id
    assert "Active user: Sarina" in capsys.readouterr().out


def test_select_user_not_found(monkeypatch, context):
    monkeypatch.setattr(
        app,
        "read_id",
        lambda _: 999
    )

    with pytest.raises(NotFoundError):
        app.select_user(context)




def test_remove_book(monkeypatch, populated_context, capsys):
    context, book_id, _ = populated_context

    monkeypatch.setattr(
        app,
        "read_id",
        lambda _: book_id
    )

    app.remove_book(context)

    assert book_id not in context["library"].books
    assert "Removed:" in capsys.readouterr().out




def test_show_books(context, capsys):
    app.show_books(context)

    assert capsys.readouterr().out



def test_show_users(context, capsys):
    app.show_users(context)

    assert capsys.readouterr().out




def test_remove_user(monkeypatch, populated_context, capsys):
    context, _, user_id = populated_context

    monkeypatch.setattr(
        app,
        "read_id",
        lambda _: user_id
    )

    app.remove_user(context)

    assert user_id not in context["library"].users
    assert "Removed user: Sarina" in capsys.readouterr().out



def test_search_books_found(monkeypatch, populated_context, capsys):
    context, _, _ = populated_context

    monkeypatch.setattr(
        "builtins.input",
        lambda _: "Python"
    )

    app.search_books(context)

    assert "Python" in capsys.readouterr().out


def test_search_books_not_found(monkeypatch, context, capsys):
    monkeypatch.setattr(
        "builtins.input",
        lambda _: "Unknown"
    )

    app.search_books(context)

    assert "No books found." in capsys.readouterr().out




def test_apply_discount_success(monkeypatch, populated_context, capsys):
    context, book_id, _ = populated_context

    inputs = iter(["10"])

    monkeypatch.setattr(
        app,
        "read_id",
        lambda _: book_id
    )

    monkeypatch.setattr(
        app,
        "read_number",
        lambda _: Decimal(next(inputs))
    )

    app.apply_discount(context)

    assert context["library"].books[book_id].price == Decimal("90.00")
    assert "Updated:" in capsys.readouterr().out


def test_apply_discount_book_not_found(monkeypatch, context):
    monkeypatch.setattr(
        app,
        "read_id",
        lambda _: 999
    )

    with pytest.raises(NotFoundError):
        app.apply_discount(context)




def test_borrow_book_success(monkeypatch, populated_context, capsys):
    context, book_id, user_id = populated_context
    context["user_id"] = user_id

    monkeypatch.setattr(
        app,
        "read_id",
        lambda _: book_id
    )

    app.borrow_book(context)

    assert book_id in context["library"].loans
    assert "Book borrowed by Sarina." in capsys.readouterr().out


def test_borrow_book_without_active_user(monkeypatch, populated_context):
    context, book_id, _ = populated_context

    monkeypatch.setattr(
        app,
        "read_id",
        lambda _: book_id
    )

    with pytest.raises(LibraryError):
        app.borrow_book(context)




def test_return_book_success(monkeypatch, populated_context, capsys):
    context, book_id, user_id = populated_context
    context["user_id"] = user_id

    context["library"].lend_book(user_id, book_id)

    monkeypatch.setattr(
        app,
        "read_id",
        lambda _: book_id
    )

    app.return_book(context)

    assert book_id not in context["library"].loans
    assert "Book returned successfully." in capsys.readouterr().out


def test_return_book_without_active_user(monkeypatch, populated_context):
    context, book_id, _ = populated_context

    monkeypatch.setattr(
        app,
        "read_id",
        lambda _: book_id
    )

    with pytest.raises(LibraryError):
        app.return_book(context)



def test_show_my_books_empty(populated_context, capsys):
    context, _, user_id = populated_context
    context["user_id"] = user_id

    app.show_my_books(context)

    output = capsys.readouterr().out

    assert "Sarina has 0 book(s)." in output
    assert "No borrowed books." in output


def test_show_my_books_with_books(populated_context, capsys):
    context, book_id, user_id = populated_context
    context["user_id"] = user_id

    context["library"].lend_book(user_id, book_id)

    app.show_my_books(context)

    output = capsys.readouterr().out

    assert "Sarina has 1 book(s)." in output
    assert "Python" in output
    assert "Total price:" in output



def test_find_book_success(monkeypatch, populated_context):
    context, book_id, _ = populated_context

    monkeypatch.setattr(
        app,
        "read_id",
        lambda _: book_id
    )

    book = app.find_book(context)

    assert book.title == "Python"


def test_find_book_not_found(monkeypatch, context):
    monkeypatch.setattr(
        app,
        "read_id",
        lambda _: 999
    )

    with pytest.raises(NotFoundError):
        app.find_book(context)



def test_compare_books_same(monkeypatch, populated_context, capsys):
    context, book_id, _ = populated_context

    inputs = iter([book_id, book_id])

    monkeypatch.setattr(
        app,
        "read_id",
        lambda _: next(inputs)
    )

    app.compare_books(context)

    assert "Same book? True" in capsys.readouterr().out


def test_compare_books_different(monkeypatch, populated_context, capsys):
    context, first_id, _ = populated_context

    second_book = Book("Django", "Alex", Decimal("150.00"))
    second_id = context["library"].add_book(second_book)

    inputs = iter([first_id, second_id])

    monkeypatch.setattr(
        app,
        "read_id",
        lambda _: next(inputs)
    )

    app.compare_books(context)

    assert "Same book? False" in capsys.readouterr().out





def test_show_title_length(monkeypatch, populated_context, capsys):
    context, book_id, _ = populated_context

    monkeypatch.setattr(
        app,
        "read_id",
        lambda _: book_id
    )

    app.show_title_length(context)

    assert "Title length: 6" in capsys.readouterr().out




def test_print_menu(capsys):
    app.print_menu()

    output = capsys.readouterr().out

    assert "University Library" in output
    assert "Add book" in output
    assert "Exit" in output




def test_main_exit(monkeypatch, capsys):
    monkeypatch.setattr(
        "builtins.input",
        lambda _: "0"
    )

    app.main()

    assert "Goodbye!" in capsys.readouterr().out


def test_main_invalid_option(monkeypatch, capsys):
    inputs = iter(["invalid", "0"])

    monkeypatch.setattr(
        "builtins.input",
        lambda _: next(inputs)
    )

    app.main()

    output = capsys.readouterr().out

    assert "Invalid option." in output
    assert "Goodbye!" in output


def test_main_valid_option(monkeypatch, capsys):
    inputs = iter(["15", "0"])

    monkeypatch.setitem(
        app.MENU,
        "15",
        ("Test option", lambda context: None)
    )

    monkeypatch.setattr(
        "builtins.input",
        lambda _: next(inputs)
    )

    app.main()

    output = capsys.readouterr().out

    assert "Goodbye!" in output


@pytest.mark.parametrize(
    "error",
    [
        LibraryError("Library error"),
        ValueError("Value error"),
    ]
)
def test_main_catches_errors(monkeypatch, capsys, error):
    inputs = iter(["15", "0"])

    def raise_error(context):
        raise error

    monkeypatch.setitem(
        app.MENU,
        "15",
        ("Error option", raise_error)
    )

    monkeypatch.setattr(
        "builtins.input",
        lambda _: next(inputs)
    )

    app.main()

    output = capsys.readouterr().out

    assert f"Error: {error}" in output
    assert "Goodbye!" in output
    
def test_main_module_execution(monkeypatch):
    import runpy

    monkeypatch.setattr(
        "builtins.input",
        lambda _: "0"
    )

    runpy.run_module("main", run_name="__main__")