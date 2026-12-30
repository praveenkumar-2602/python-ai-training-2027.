"""
Day 2 - Task 01: Slicing & Built-in Data Types
Real-World Scenario: Restaurant order ticket & daily orders slicing.
"""

# String slicing 
order_ticket = "2026-12-17 | TABLE_05 | ORDER_9845 | SERVED"

order_date = order_ticket[:10]          # First 10 chars
table_num = order_ticket[13:21]         # Index 13 to 20
order_id = order_ticket[24:34]          # Index 24 to 33
order_status = order_ticket[-6:]        # Last 6 chars (negative index)
reversed_id = "9845"[::-1]              # Step -1 reverses the string

print("Order Date   :", order_date)
print("Table        :", table_num)
print("Order ID     :", order_id)
print("Status       :", order_status)
print("Reversed ID  :", reversed_id)

# List slicing 
daily_orders = [120, 150, 180, 210, 195, 240, 300]

weekday_start = daily_orders[:3]        # First 3 days (Mon–Wed)
midweek = daily_orders[2:5]             # Wed–Fri
weekend_rush = daily_orders[-2:]        # Last 2 days (Sat–Sun)
alternate_days = daily_orders[::2]      # Every 2nd day
reverse_week = daily_orders[::-1]       # Sun back to Mon

print("\nMon–Wed      :", weekday_start)
print("Wed–Fri      :", midweek)
print("Sat–Sun      :", weekend_rush)
print("Every 2nd day:", alternate_days)
print("Reversed week:", reverse_week)