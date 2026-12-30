"""
Task 03: Data Type Functions and Methods
"""

#  String (str) functions & methods
dish = "  masala dosa  "
clean_dish = dish.strip().title()
print("Dish       :", clean_dish)
print("Uppercase  :", clean_dish.upper())
print("Length     :", len(clean_dish))
print("Replace    :", clean_dish.replace("Masala", "Ghee"))

# Numeric (int & float) functions
prices = [80.5, 40.0, 220.75, 30.25]
total = sum(prices)
print("\nTotal Bill :", round(total, 2))
print("Highest    :", max(prices))
print("Lowest     :", min(prices))
print("Item Count :", len(prices))

#  List methods
order = ["Idli", "Vada", "Dosa"]
order.append("Filter Coffee")
order.remove("Vada")
order.sort()
print("\nFinal Order:", order)

# (dict) methods
bill = {"table": 5, "items": 3, "total": 371.50}
print("\nTable No   :", bill.get("table"))
print("Keys       :", list(bill.keys()))
print("Values     :", list(bill.values()))
bill.update({"status": "Paid"})
print("Updated    :", bill)

#  Set methods 
morning_items = {"Idli", "Dosa", "Coffee"}
evening_items = {"Dosa", "Bonda", "Tea"}
print("\nAll Items  :", morning_items.union(evening_items))
print("Common     :", morning_items.intersection(evening_items))

#  Tuple methods 
table_coords = (1, 5, 1)
print("\nCount of 1 :", table_coords.count(1))
print("Index of 5 :", table_coords.index(5))