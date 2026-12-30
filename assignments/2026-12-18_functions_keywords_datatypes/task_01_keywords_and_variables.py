"""
Task 01: Python Keywords and Variables
"""

import keyword

# 1. Python reserved keywords
print("Total Python keywords:", len(keyword.kwlist))
print("Keywords:", keyword.kwlist)

# 2. Variables (restaurant order details)
restaurant_name = "andhra spice"
table_number = 5
bill_amount = 450.50
is_paid = True
coupon_code = None

print("\nRestaurant :", restaurant_name)
print("Table      :", table_number)
print("Bill       : Rs.", bill_amount)
print("Paid       :", is_paid)

# 3. Using common keywords (if, else, and, or, not, in, is)
menu = ["Masala Dosa", "Idli",]
order_item = "Masala Dosa"

if order_item in menu and is_paid:
    print(f"\n{order_item} is available and paid.")
else:
    print(f"\nCheck order for {order_item}.")

if coupon_code is None:
    print("No coupon.")

if not (table_number == 0 or bill_amount <= 0):
    print("Valid order")