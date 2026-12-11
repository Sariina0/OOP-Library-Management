from decimal import Decimal, InvalidOperation

from exceptions import LibraryError, NotFoundError
from models import Book, Library
from search import SearchEngine
from utils import total_price
from validation.validators import parse_id



def read_number(prompt):
    while True:
        try:
            return Decimal(input(prompt))
        except (InvalidOperation, ValueError):
            print("Please enter a valid number.")


def read_id(prompt="ID: "):
    while True:
        try:
            return parse_id(input(prompt))
        except ValueError as error:
            print(error)


def read_book():
    title = input("Title: ")
    author = input("Author: ")
    price = read_number("Price: ")

    return Book(title, author, price)


def get_active_user(context):
    user_id = context["user_id"]

    if user_id is None:
        raise LibraryError("Please register or select a user first.")

    users = context["library"].users

    if user_id not in users:
        raise NotFoundError("User not found.")

    return users[user_id]


def add_book(context):
    book = read_book()
    book_id = context["library"].add_book(book)

    print(f"Book added with ID {book_id}.")



def add_user(context):
    name = input("User name: ")

    user_id = context["library"].add_user(name)
    context["user_id"] = user_id

    print(f"User registered with ID {user_id}.")
    print(f"Active user: {name}")



def select_user(context):
    user_id = read_id("User ID: ")

    users = context["library"].users

    if user_id not in users:
        raise NotFoundError("User not found.")

    context["user_id"] = user_id

    print(f"Active user: {users[user_id].name}")


def remove_book(context):
    book_id = read_id("Book ID: ")

    book = context["library"].remove_book(book_id)

    print(f"Removed: {book}")



def show_books(context):
    context["library"].show_books()



def show_users(context):
    context["library"].show_users()



def remove_user(context):
    user_id = read_id("User ID: ")
    user = context["library"].remove_user(user_id)
    print(f"Removed user: {user.name}")



def search_books(context):
    keyword = input("Keyword: ")

    results = context["search"](keyword)

    if not results:
        print("No books found.")
        return

    for book_id, book in results.items():
        print(f"[{book_id}] {book}")



def apply_discount(context):
    book_id = read_id("Book ID: ")

    book = context["library"].books.get(book_id)

    if book is None:
        raise NotFoundError("Book not found.")

    percent = read_number("Discount percent: ")

    book.apply_discount(percent)

    print(f"Updated: {book}")



def borrow_book(context):
    user = get_active_user(context)
    book_id = read_id("Book ID: ")

    context["library"].lend_book(user.user_id, book_id)

    print(f"Book borrowed by {user.name}.")



def return_book(context):
    user = get_active_user(context)
    book_id = read_id("Book ID: ")

    context["library"].receive_book(user.user_id, book_id)

    print("Book returned successfully.")



def show_my_books(context):
    user = get_active_user(context)

    borrowed_books = user.borrowed_books

    print(f"{user.name} has {len(user)} book(s).")

    if not borrowed_books:
        print("No borrowed books.")
        return

    for book_id, book in borrowed_books.items():
        print(f"[{book_id}] {book}")

    total = total_price(*borrowed_books.values())

    print(f"Total price: {total:,.2f}")



def find_book(context):
    book_id = read_id("Book ID: ")

    book = context["library"].books.get(book_id)

    if book is None:
        raise NotFoundError("Book not found.")

    return book



def compare_books(context):
    first_book = find_book(context)
    second_book = find_book(context)

    print(f"Same book? {first_book == second_book}")



def show_title_length(context):
    book = find_book(context)

    print(f"Title length: {len(book)}")


MENU = {
    "1": ("Add book", add_book),
    "2": ("Remove book", remove_book),
    "3": ("Show books", show_books),
    "4": ("Search books", search_books),
    "5": ("Apply discount", apply_discount),
    "6": ("Borrow a book", borrow_book),
    "7": ("Return a book", return_book),
    "8": ("My books", show_my_books),
    "9": ("Compare two books", compare_books),
    "10": ("Title length", show_title_length),
    "11": ("Register user", add_user),
    "12": ("Select user", select_user),
    "13": ("Show users", show_users),
    "14": ("Remove user", remove_user),
    "0": ("Exit", None),
}


def print_menu():
    print("\n--- University Library ---")

    for key, (label, _) in MENU.items():
        print(f"{key}. {label}")


def main():
    library = Library()

    context = {
        "library": library,
        "search": SearchEngine(library),
        "user_id": None,
    }

    while True:
        print_menu()

        choice = input("Choice: ").strip()

        if choice == "0":
            break

        if choice not in MENU:
            print("Invalid option.")
            continue

        try:
            MENU[choice][1](context)

        except (LibraryError, ValueError) as error:
            print(f"Error: {error}")

    print("Goodbye!")


if __name__ == "__main__":
    main()