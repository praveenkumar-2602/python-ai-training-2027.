"""
Day 1 - Task 02: Prevent List Accumulation (Mutable Default Argument Fix)
"""

def add_to_cart(item, cart=[]):
    cart.append(item)
    return cart

# Customer A orders Masala Dosa
customer_a = add_to_cart("Masala Dosa")
print("Customer A cart:", customer_a)

# Customer B orders Filter Coffee (expects ONLY Filter Coffee!)
customer_b = add_to_cart("Filter Coffee")
print("Customer B cart:", customer_b)  

# Customer C orders Idli
customer_c = add_to_cart("Idli")
print("Customer C cart:", customer_c)  # BUG: keeps growing across calls!

# Prove all 3 variables point to the EXACT same list in memory
print(f"Same object in memory? {customer_a is customer_b is customer_c}")
print(f"Memory IDs -> A: {id(customer_a)}, B: {id(customer_b)}, C: {id(customer_c)}")


print("\n" + "=" * 60)
print("SCENARIO 2: THE FIX (Use None as Default)")
print("=" * 60)

def add_to_cart_fixed(item, cart=None):
    # Create a brand-new list every time no cart is passed
    if cart is None:
        cart = []
    cart.append(item)
    return cart

# Now each customer gets their own fresh cart
order_a = add_to_cart_fixed("Masala Dosa")
order_b = add_to_cart_fixed("Filter Coffee")
order_c = add_to_cart_fixed("Idli")

print("Order A cart:", order_a)  # ['Masala Dosa']
print("Order B cart:", order_b)  # ['Filter Coffee']
print("Order C cart:", order_c)  # ['Idli']
print(f"Same object in memory? {order_a is order_b is order_c}")  # False

# Passing an existing cart STILL works when you actually want to add to it
add_to_cart_fixed("Vada", order_a)
print("Order A after adding Vada:", order_a)  # ['Masala Dosa', 'Vada']


print("\n" + "=" * 60)
print("SCENARIO 3: REAL-WORLD ETL BATCH LOGGING (Bonus)")
print("=" * 60)

def log_batch_errors(error_msg, error_log=None):
  
    if error_log is None:
        error_log = []
    error_log.append(error_msg)
    return error_log

monday_errors = log_batch_errors("Missing dealer_id in row 12")
tuesday_errors = log_batch_errors("Null timestamp in row 45")

print("Monday ETL errors :", monday_errors)
print("Tuesday ETL errors:", tuesday_errors)  # Clean! Monday's error did not carry over to Tuesday's log   