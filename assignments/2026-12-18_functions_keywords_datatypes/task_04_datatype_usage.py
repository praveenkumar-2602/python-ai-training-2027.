"""
Task 04: Data Type Usage in Practice
"""

# str: restaurant name and customer name
restaurant = "andhra spice"
customer = "Praveen"

# int and float: table number and tax rate
table_no = 5
tax_rate = 0.05

# bool and None: payment status
is_paid = True
coupon = None

# tuple: fixed  info (city, phone)
branch_info = ("Chennai", "044-12345678")

# list of dicts: ordered items
order_items = [
    {"name": "Masala Dosa", "qty": 2, "price": 80.0},
    {"name": "Filter Coffee", "qty": 2, "price": 30.0},
    {"name": "Paneer Biryani", "qty": 1, "price": 220.0},
]

# set: unique dish names ordered
unique_dishes = {item["name"] for item in order_items}

# bill caluclation
subtotal = sum(item["qty"] * item["price"] for item in order_items)
tax = round(subtotal * tax_rate, 2)
total = round(subtotal + tax, 2)

print("Restaurant    :", restaurant, "-", branch_info[0])
print("Customer      :", customer, "| Table:", table_no)
print("Unique Dishes :", unique_dishes)
print("Subtotal      : Rs.", subtotal)
print("Tax (5%)      : Rs.", tax)
