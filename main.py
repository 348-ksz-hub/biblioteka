"""Главен файл на проекта „Библиотека“. Стартиране: python main.py"""

from tabulate import tabulate

from models import Library

# Тюпъл: менюто не се променя, докато програмата работи
MENU = (
    "1. Покажи всички книги",
    "2. Добави книга",
    "3. Търси книга",
    "4. Подреди книгите",
    "5. Заеми книга",
    "6. Върни книга",
    "7. Покажи жанровете",
    "0. Изход",
)

# Речник: изборът на потребителя -> поле, по което се подрежда
SORT_OPTIONS = {"1": "title", "2": "author", "3": "year"}

# Списък от тюпъли с примерни книги за първото стартиране
SAMPLE_BOOKS = [
    ("Под игото", "Иван Вазов", 1894, "роман"),
    ("Бай Ганьо", "Алеко Константинов", 1895, "сатира"),
    ("Тютюн", "Димитър Димов", 1951, "роман"),
    ("Железният светилник", "Димитър Талев", 1952, "роман"),
]


def show_books(books):
    """Отпечатва списък с книги като таблица."""
    if not books:
        print("Няма намерени книги.")
        return
    rows = []
    for book in books:
        if book.is_available():
            status = "свободна"
        else:
            status = f"заета от {book.reader}"
        rows.append(
            [book.number, book.title, book.author, book.year, book.genre, status]
        )
    headers = ["№", "Заглавие", "Автор", "Година", "Жанр", "Статус"]
    print(tabulate(rows, headers=headers, tablefmt="grid"))


def read_number(message):
    """Пита, докато потребителят въведе цяло число."""
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Моля, въведете цяло число.")


def read_text(message):
    """Пита, докато потребителят въведе непразен текст."""
    while True:
        text = input(message).strip()
        if text:
            return text
        print("Полето не може да е празно.")


def main():
    library = Library()
    if not library.load():
        for title, author, year, genre in SAMPLE_BOOKS:
            library.add_book(title, author, year, genre)

    while True:
        print("\n=== БИБЛИОТЕКА ===")
        for line in MENU:
            print(line)
        choice = input("Изберете: ").strip()

        if choice == "1":
            show_books(library.books)
        elif choice == "2":
            title = read_text("Заглавие: ")
            author = read_text("Автор: ")
            year = read_number("Година: ")
            genre = read_text("Жанр: ").lower()
            book = library.add_book(title, author, year, genre)
            library.save()
            print(f"Добавена е книга № {book.number}.")
        elif choice == "3":
            show_books(library.search(read_text("Заглавие или автор: ")))
        elif choice == "4":
            option = input("По: 1) заглавие  2) автор  3) година: ").strip()
            if option in SORT_OPTIONS:
                show_books(library.sort_books(SORT_OPTIONS[option]))
            else:
                print("Няма такъв избор.")
        elif choice == "5":
            number = read_number("Номер на книга: ")
            reader = read_text("Име на читател: ")
            print(library.lend_book(number, reader))
            library.save()
        elif choice == "6":
            print(library.return_book(read_number("Номер на книга: ")))
            library.save()
        elif choice == "7":
            print("Жанрове:", ", ".join(sorted(library.get_genres())))
        elif choice == "0":
            library.save()
            print("Довиждане!")
            break
        else:
            print("Няма такъв избор.")


if __name__ == "__main__":
    main()
