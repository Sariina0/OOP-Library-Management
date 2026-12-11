from validation.validators import validate_text


class SearchEngine:

    def __init__(self, library):
        self.library = library

    def __call__(self, keyword):
        keyword = validate_text(
            keyword, "Search keyword"
        ).casefold()

        results = {}

        for book_id, book in self.library.books.items():
            if (
                keyword in book.title.casefold()
                or keyword in book.author.casefold()
            ):
                results[book_id] = book

        return results