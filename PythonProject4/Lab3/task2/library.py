class Taggable:
    def tag(self):
        raise NotImplementedError


class Book(Taggable):
    _next_code = 1

    def __init__(self, author, title):
        if not title or title.strip() == "":
            raise ValueError("Название книги не может быть пустым")

        self._author = author
        self._title = title
        self._code = None

    def set_code(self, code):
        self._code = code

    def tag(self):
        words = self._title.split()
        return [word for word in words if word and word[0].isupper()]

    def __str__(self):
        author_short = self._author.split()
        if len(author_short) > 1:
            author_str = f"{author_short[0][0]}.{author_short[1][0]}."
        else:
            author_str = self._author
        return f"[{self._code}] {author_str} '{self._title}'"


class Library:
    def __init__(self, number, address):
        self._number = number
        self._address = address
        self._books = []
        self._next_code = 1

    def __iadd__(self, book):
        if isinstance(book, Book):
            book.set_code(self._next_code)
            self._next_code += 1
            self._books.append(book)
        return self

    def __iter__(self):
        return iter(self._books)


if __name__ == "__main__":
    lib = Library(1, '51 Some str., NY')
    lib += Book('Leo Tolstoi', 'War and Peace')
    lib += Book('Charles Dickens', 'David Copperfield')

    for book in lib:
        print(book)
        print(book.tag())