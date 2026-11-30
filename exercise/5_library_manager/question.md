# Project 5 - Library Manager (Harder)

**Lessons used:** functions + return, list of dictionaries, loops, conditions, string methods

## Data (already in `my_solution.py`)
A list of books. Each book is a dictionary.
```python
library = [
    {"title": "Python Basics", "author": "Sara", "year": 2020, "available": True},
    {"title": "Data Science", "author": "Omar", "year": 2018, "available": False},
    {"title": "Web Design", "author": "Huda", "year": 2022, "available": True},
    {"title": "AI for Everyone", "author": "Sara", "year": 2023, "available": True},
]
```

## Write these functions
| Function | What it does |
|----------|--------------|
| `show_books(books)` | Prints every book: `1. Title by Author (Year) - Available` (or `Borrowed`). Use `enumerate(books, start=1)`. |
| `find_book(books, title)` | **Returns** the book dictionary whose title matches, ignoring capital letters. Returns `None` if not found. |
| `borrow_book(books, title)` | Uses `find_book`. **Returns** a message (see below). If it works, set `available` to `False`. |
| `return_book(books, title)` | Uses `find_book`. **Returns** a message. If it works, set `available` to `True`. |
| `add_book(books, title, author, year)` | Appends a new available book. Returns `Added '<title>'`. |
| `books_by_author(books, author)` | **Returns** a list of the titles by that author. |
| `count_available(books)` | **Returns** how many books are available. |
| `newest_book(books)` | **Returns** the book with the biggest year (use a loop, not `max`). |

## Messages
Use the **real title from the library** in messages (so `"python basics"` prints as `'Python Basics'`).

- borrow: `You borrowed '<title>'` / `Sorry, '<title>' is already borrowed` / `'<title>' is not in the library`
- return: `Thank you for returning '<title>'` / `'<title>' was not borrowed` / `'<title>' is not in the library`

## Main program (already written in `my_solution.py`)
The bottom of `my_solution.py` already calls your functions. **Do not change it** -
just write the functions above it until the output matches.

## Expected output
```
--- All books ---
1. Python Basics by Sara (2020) - Available
2. Data Science by Omar (2018) - Borrowed
3. Web Design by Huda (2022) - Available
4. AI for Everyone by Sara (2023) - Available
--- Actions ---
You borrowed 'Python Basics'
Sorry, 'Python Basics' is already borrowed
'Cooking 101' is not in the library
Thank you for returning 'Data Science'
'Web Design' was not borrowed
Added 'Cyber Security'
--- After actions ---
1. Python Basics by Sara (2020) - Borrowed
2. Data Science by Omar (2018) - Available
3. Web Design by Huda (2022) - Available
4. AI for Everyone by Sara (2023) - Available
5. Cyber Security by Ali (2024) - Available
--- Stats ---
Books by Sara: ['Python Basics', 'AI for Everyone']
Available: 4 of 5
Newest book: Cyber Security (2024)
```
