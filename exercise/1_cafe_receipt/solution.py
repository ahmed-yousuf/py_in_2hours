# Project 1 - Cafe Receipt (solution)

customer = "Sara"
coffee_price = "15.50"
coffee_qty = "2"
cake_price = 22.75
cake_qty = 1
vat_rate = 0.15

# Step 1: convert text to numbers
coffee_price = float(coffee_price)
coffee_qty = int(coffee_qty)

# Step 2: calculate
coffee_total = coffee_price * coffee_qty
cake_total = cake_price * cake_qty
subtotal = coffee_total + cake_total
vat = subtotal * vat_rate
total = subtotal + vat

# Step 3: print the receipt
print("=" * 30)
print("CAFE RECEIPT")
print("=" * 30)
print(f"Customer: {customer}")
print(f"Coffee x {coffee_qty} = {coffee_total:.2f} SAR")
print(f"Cake x {cake_qty} = {cake_total:.2f} SAR")
print("-" * 30)
print(f"Subtotal: {subtotal:.2f} SAR")
print(f"VAT {int(vat_rate * 100)}%: {vat:.2f} SAR")
print(f"Total: {total:.2f} SAR")
print(f"Rounded total: {round(total)} SAR")
print("=" * 30)
print("Type of coffee_price after conversion:", type(coffee_price))
