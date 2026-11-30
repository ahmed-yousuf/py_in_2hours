# Project 1 - Cafe Receipt (Easy)

**Lessons used:** printing, variables, data types, type conversion

## Story
Sara bought some things from a cafe. Print her receipt.

## Data (already in `my_solution.py`)
```python
customer = "Sara"
coffee_price = "15.50"   # careful: this is TEXT, not a number!
coffee_qty = "2"         # this is TEXT too
cake_price = 22.75
cake_qty = 1
vat_rate = 0.15
```

## Tasks
1. Convert `coffee_price` to a **float** and `coffee_qty` to an **int**.
2. Calculate:
   - `coffee_total` = coffee price x coffee quantity
   - `cake_total` = cake price x cake quantity
   - `subtotal` = coffee_total + cake_total
   - `vat` = subtotal x vat_rate
   - `total` = subtotal + vat
3. Print the receipt exactly like below. Show money with **2 decimal places** (`:.2f`).
4. The last line shows the total **rounded to a whole number** with `round()`.
5. The line under the title is `=` repeated 30 times. The line before the subtotal is `-` repeated 30 times.

## Expected output
```
==============================
CAFE RECEIPT
==============================
Customer: Sara
Coffee x 2 = 31.00 SAR
Cake x 1 = 22.75 SAR
------------------------------
Subtotal: 53.75 SAR
VAT 15%: 8.06 SAR
Total: 61.81 SAR
Rounded total: 62 SAR
==============================
Type of coffee_price after conversion: <class 'float'>
```

Hint: `15%` comes from `vat_rate * 100`. Convert it to `int` so it prints `15`, not `15.0`.
