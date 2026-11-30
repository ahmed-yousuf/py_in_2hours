print("=" * 30)
print("CAFE RECEIPT")
print("=" * 30)

customer = "Sara"
coffee_price = "15.50"   # TEXT
coffee_qty = "2"         # TEXT
cake_price = 22.75
cake_qty = 1
vat_rate = 0.15

coffee_total = float(coffee_price) * int(coffee_qty)
cake_total = cake_price * cake_qty
subtotal = coffee_total + cake_total
vat = subtotal * vat_rate
total = subtotal + vat
rounded_total = round(total)

print(f"customer: {customer}")
print(f"coffee x 2: {coffee_total} SAR")
print(f"cake x 1: {cake_total} SAR")
print("-" * 30)
print(f"subtotal: {subtotal} SAR")
print(f"vat 15%: {vat} SAR")
print(f"total: {rounded_total} SAR")
print("=" * 30)
print(f"type of coffee_price after conversion: {type(float(coffee_price))}")

