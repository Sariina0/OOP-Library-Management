from validation.validators import parse_id
from exceptions import LoanError, NotFoundError, ValidationError

from models.book import Book
from models.user import User


class Library:

    def __init__(self):
        self._books = {}
        self._users = {}
        self._loans = {}

        self._next_book_id = 1
        self._next_user_id = 1

    @property
    def books(self):
        return self._books.copy()

    @property
    def users(self):
        return self._users.copy()

    @property
    def loans(self):
        return self._loans.copy()

    def __len__(self):
        return len(self._books)

    def add_book(self, book):
        if not isinstance(book, Book):
            raise ValidationError("Book must be a Book object.")
        book_id = self._next_book_id

        self._books[book_id] = book
        self._next_book_id += 1

        return book_id

    def add_user(self, name):
        user_id = self._next_user_id

        user = User(user_id, name)

        self._users[user_id] = user
        self._next_user_id += 1

        return user_id

    def remove_book(self, book_id):
        book_id = parse_id(book_id)

        if book_id not in self._books:
            raise NotFoundError("Book not found.")

        if book_id in self._loans:
            raise LoanError("Cannot remove a borrowed book.")

        return self._books.pop(book_id)

    def remove_user(self, user_id):
        user_id = parse_id(user_id)

        if user_id not in self._users:
            raise NotFoundError("User not found.")

        user = self._users[user_id]

        if len(user) > 0:
            raise LoanError("Cannot remove a user with borrowed books.")

        return self._users.pop(user_id)

    def lend_book(self, user_id, book_id):
        user_id = parse_id(user_id)
        book_id = parse_id(book_id)

        if user_id not in self._users:
            raise NotFoundError("User not found.")

        if book_id not in self._books:
            raise NotFoundError("Book not found.")

        if book_id in self._loans:
            raise LoanError("This book is already borrowed.")

        user = self._users[user_id]
        book = self._books[book_id]

        user._add_borrowed_book(book_id, book)
        self._loans[book_id] = user_id

    def receive_book(self, user_id, book_id):
        user_id = parse_id(user_id)
        book_id = parse_id(book_id)

        if user_id not in self._users:
            raise NotFoundError("User not found.")

        if book_id not in self._books:
            raise NotFoundError("Book not found.")

        if book_id not in self._loans:
            raise LoanError("This book is not borrowed.")

        if self._loans[book_id] != user_id:
            raise LoanError("This book belongs to another user's loan.")

        user = self._users[user_id]

        book = user._remove_borrowed_book(book_id)
        del self._loans[book_id]

        return book

    def show_books(self):
        if not self._books:
            print("The library is empty.")
            return

        for book_id, book in self._books.items():
            status = (
                "Borrowed"
                if book_id in self._loans
                else "Available"
            )

            print(f"[{book_id}] {book} - {status}")

    def show_users(self):
        if not self._users:
            print("No users registered.")
            return

        for user_id, user in self._users.items():
            print(f"[{user_id}] {user}")