# Project 4 - Shopping Cart (Medium+)

**Lessons used:** lists, tuples, dictionaries, for loops, break / continue

## Data (already in `my_solution.py`)
```python
prices = {"milk": 6.5, "bread": 4.0, "eggs": 12.0, "cheese": 18.75, "juice": 9.25}

shopping_list = [
    ("milk", 2),
    ("chocolate", 1),
    ("eggs", 1),
    ("bread", 0),
    ("cheese", 2),
    ("bread", 3),
    ("STOP", 0),
    ("juice", 3),
]

budget = 55.0
cart = {}        # item -> quantity
total = 0.0
not_found = []
```

## Rules - check them in THIS order for every (item, qty)
1. If the item is `"STOP"` -> print `Customer said STOP - finished shopping.` and **stop the loop** (`break`).
2. If qty is 0 or less -> print `Skipping <item>: quantity is 0` and go to the next item (`continue`).
3. If the item is **not** in `prices` -> print `Sorry, we don't sell <item>`, add it to `not_found`, and `continue`.
4. cost = price x qty. If `total + cost` is more than the budget -> print `Cannot add <item>: over budget` and `continue`.
5. Otherwise add it to `cart`, add cost to `total`, and print `Added <qty> x <item> = <cost> SAR`.

## After the loop
- Print the cart: one line per item: `- item: qty` (use `.items()`)
- Number of different items in the cart (`len`)
- Total units (`sum` of the cart values)
- Total and what is left from the budget, both with 2 decimals

Notice: `juice` is never checked because the loop stopped at `STOP`.

## Expected output
```
Added 2 x milk = 13.00 SAR
Sorry, we don't sell chocolate
Added 1 x eggs = 12.00 SAR
Skipping bread: quantity is 0
Cannot add cheese: over budget
Added 3 x bread = 12.00 SAR
Customer said STOP - finished shopping.
=========================
CART
- milk: 2
- eggs: 1
- bread: 3
=========================
Items in cart: 3
Total units: 6
Total: 37.00 SAR
Left from budget: 18.00 SAR
Not found: ['chocolate']
```
