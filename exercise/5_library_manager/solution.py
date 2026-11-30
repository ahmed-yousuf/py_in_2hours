# Project 5 - Library Manager (solution)

library = [
    {"title": "Python Basics", "author": "Sara", "year": 2020, "available": True},
    {"title": "Data Science", "author": "Omar", "year": 2018, "available": False},
    {"title": "Web Design", "author": "Huda", "year": 2022, "available": True},
    {"title": "AI for Everyone", "author": "Sara", "year": 2023, "available": True},
]


def show_books(books):
    """Print every book with a number and its status."""
    for number, book in enumerate(books, start=1):
        status = "Available" if book["available"] else "Borrowed"
        print(f"{number}. {book['title']} by {book['author']} ({book['year']}) - {status}")


def find_book(books, title):
    """Return the book with this title (any capital letters), or None."""
    for book in books:
        if book["title"].lower() == title.lower():
            return book
    return None


def borrow_book(books, title):
    book = find_book(books, title)
    if book is None:
        return f"'{title}' is not in the library"
    if not book["available"]:
        return f"Sorry, '{book['title']}' is already borrowed"
    book["available"] = False
    return f"You borrowed '{book['title']}'"


def return_book(books, title):
    book = find_book(books, title)
    if book is None:
        return f"'{title}' is not in the library"
    if book["available"]:
        return f"'{book['title']}' was not borrowed"
    book["available"] = True
    return f"Thank you for returning '{book['title']}'"


def add_book(books, title, author, year):
    books.append({"title": title, "author": author, "year": year, "available": True})
    return f"Added '{title}'"


def books_by_author(books, author):
    """Return a list of titles written by this author."""
    titles = []
    for book in books:
        if book["author"] == author:
            titles.append(book["title"])
    return titles


def count_available(books):
    count = 0
    for book in books:
        if book["available"]:
            count += 1
    return count


def newest_book(books):
    newest = books[0]
    for book in books:
        if book["year"] > newest["year"]:
            newest = book
    return newest


# ---------------- main program ----------------
print("--- All books ---")
show_books(library)

print("--- Actions ---")
print(borrow_book(library, "python basics"))
print(borrow_book(library, "Python Basics"))
print(borrow_book(library, "Cooking 101"))
print(return_book(library, "Data Science"))
print(return_book(library, "Web Design"))
print(add_book(library, "Cyber Security", "Ali", 2024))

print("--- After actions ---")
show_books(library)

print("--- Stats ---")
print("Books by Sara:", books_by_author(library, "Sara"))
print(f"Available: {count_available(library)} of {len(library)}")
newest = newest_book(library)
print(f"Newest book: {newest['title']} ({newest['year']})")
