"""Класове за проекта „Библиотека“."""

import json
import os


class Book:
    """Една книга в библиотеката."""

    def __init__(self, number, title, author, year, genre, reader=None):
        self.number = number
        self.title = title
        self.author = author
        self.year = year
        self.genre = genre
        self.reader = reader  # None означава, че книгата е свободна

    def is_available(self):
        """Връща True, ако книгата не е заета."""
        return self.reader is None

    def to_dict(self):
        """Превръща книгата в речник, за да се запише във файл."""
        return {
            "number": self.number,
            "title": self.title,
            "author": self.author,
            "year": self.year,
            "genre": self.genre,
            "reader": self.reader,
        }


class Library:
    """Библиотека, която съхранява и управлява книги."""

    def __init__(self, filename="books.json"):
        self.filename = filename
        self.books = []  # списък с обекти от клас Book

    def add_book(self, title, author, year, genre):
        """Добавя нова книга и ѝ дава следващия свободен номер."""
        number = 1
        for book in self.books:
            if book.number >= number:
                number = book.number + 1
        new_book = Book(number, title, author, year, genre)
        self.books.append(new_book)
        return new_book

    def find_by_number(self, number):
        """Връща книгата с дадения номер или None, ако няма такава."""
        for book in self.books:
            if book.number == number:
                return book
        return None

    def search(self, text):
        """Търси по част от заглавието или автора."""
        text = text.lower()
        results = []
        for book in self.books:
            if text in book.title.lower() or text in book.author.lower():
                results.append(book)
        return results

    def sort_books(self, key):
        """Връща нов списък, подреден по 'title', 'author' или 'year'."""
        if key == "year":
            return sorted(self.books, key=lambda book: book.year)
        return sorted(self.books, key=lambda book: getattr(book, key).lower())

    def lend_book(self, number, reader):
        """Заема книга на читател. Връща съобщение за резултата."""
        book = self.find_by_number(number)
        if book is None:
            return "Няма книга с такъв номер."
        if not book.is_available():
            return f"Книгата вече е заета от {book.reader}."
        book.reader = reader
        return f"„{book.title}“ е заета от {reader}."

    def return_book(self, number):
        """Връща заета книга. Връща съобщение за резултата."""
        book = self.find_by_number(number)
        if book is None:
            return "Няма книга с такъв номер."
        if book.is_available():
            return "Тази книга не е заета."
        book.reader = None
        return f"„{book.title}“ е върната."

    def get_genres(self):
        """Връща множество (set) с жанровете, без повторения."""
        genres = set()
        for book in self.books:
            genres.add(book.genre)
        return genres

    def save(self):
        """Записва всички книги във файл."""
        data = [book.to_dict() for book in self.books]
        with open(self.filename, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)

    def load(self):
        """Зарежда книгите от файл. Връща False, ако файлът липсва."""
        if not os.path.exists(self.filename):
            return False
        with open(self.filename, encoding="utf-8") as file:
            data = json.load(file)
        self.books = [Book(**item) for item in data]
        return True
