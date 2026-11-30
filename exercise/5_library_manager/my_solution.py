# Project 5 - Library Manager
# Read question.md, then replace every `pass` with your code.
# Check your answer with:  python3 check.py 5   (from the exercise folder)

library = [
    {"title": "Python Basics", "author": "Sara", "year": 2020, "available": True},
    {"title": "Data Science", "author": "Omar", "year": 2018, "available": False},
    {"title": "Web Design", "author": "Huda", "year": 2022, "available": True},
    {"title": "AI for Everyone", "author": "Sara", "year": 2023, "available": True},
]


def show_books(books):
    """Print every book with a number and its status."""
    pass


def find_book(books, title):
    """Return the book with this title (any capital letters), or None."""
    pass


def borrow_book(books, title):
    """Borrow a book and return a message."""
    pass


def return_book(books, title):
    """Return a book and return a message."""
    pass


def add_book(books, title, author, year):
    """Add a new available book and return a message."""
    pass


def books_by_author(books, author):
    """Return a list of titles written by this author."""
    pass


def count_available(books):
    """Return how many books are available."""
    pass


def newest_book(books):
    """Return the book with the biggest year."""
    pass


# ---------------- main program (do not change) ----------------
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
