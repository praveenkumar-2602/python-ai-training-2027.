
# 1. For loop + if/else (Simple menu check)
orders = [
    ("Masala Dosa", 80),
    ("Idli", 40),
    ("Paneer Biryani", 220),
    ("Filter Coffee", 30),
]

total = 0

for item, price in orders:
    total = total + price
    if price >= 100:
        print(f"{item} - Rs. {price} (Main Course)")
    else:
        print(f"{item} - Rs. {price} (Light Item)")

print("Total Bill: Rs.", total)

# 2. If/else on total bill
if total >= 300:
    print("Free sweet included!")
else:
    print("No free sweet on this order.")

# 3. While loop (Serving order)
count = 1
while count <= 3:
    print(f"Checking order status... attempt {count}")
    count = count + 1

print("Order is ready!")