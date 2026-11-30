# Project 4 - Shopping Cart (solution)

prices = {"milk": 6.5, "bread": 4.0, "eggs": 12.0, "cheese": 18.75, "juice": 9.25}

# what the customer wants to buy, in order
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
cart = {}
total = 0.0
not_found = []

for item, qty in shopping_list:
    if item == "STOP":
        print("Customer said STOP - finished shopping.")
        break
    if qty <= 0:
        print(f"Skipping {item}: quantity is 0")
        continue
    if item not in prices:
        print(f"Sorry, we don't sell {item}")
        not_found.append(item)
        continue

    cost = prices[item] * qty
    if total + cost > budget:
        print(f"Cannot add {item}: over budget")
        continue

    cart[item] = qty
    total += cost
    print(f"Added {qty} x {item} = {cost:.2f} SAR")

print("=" * 25)
print("CART")
for item, qty in cart.items():
    print(f"- {item}: {qty}")
print("=" * 25)
print("Items in cart:", len(cart))
print("Total units:", sum(cart.values()))
print(f"Total: {total:.2f} SAR")
print(f"Left from budget: {budget - total:.2f} SAR")
print("Not found:", not_found)
