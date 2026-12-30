"""
Day 1 - Task 01: All 15 Built-in Python Data Types
"""

# 1. str (Text Type) — Real-world: Customer name / raw CSV text
raw_name = "  praveen kumar g  "
clean_name = raw_name.strip().title()           # methods: .strip(), .title()
words = clean_name.split(" ")                   # method: .split()
print(f"\n1. str       | Clean: '{clean_name}' | Words: {words} | len(): {len(clean_name)}")

# 2. int (Numeric) — Real-world: Daily orders / plate count
orders_morning = 120
orders_evening = 185
total_orders = orders_morning + orders_evening
print(f"2. int       | Total: {total_orders} | abs(-15): {abs(-15)} | bit_length(): {total_orders.bit_length()}")

# 3. float (Numeric) — Real-world: Fuel price / bill amount

petrol_price = 108.756
rounded_price = round(petrol_price, 2)          # built-in function: round()
print(f"3. float     | Rounded: {rounded_price} | is_integer(): {petrol_price.is_integer()}")

# 4. complex (Numeric) — Real-world: Electrical / signal phase
signal = 3 + 4j
print(f"4. complex   | Signal: {signal} | real: {signal.real} | imag: {signal.imag} | magnitude abs(): {abs(signal)}")

# 5. list (Sequence, Mutable) — Real-world: Shopping / task queue

tasks = ["SQL check", "Airflow DAG"]

tasks.append("Push to GitHub")                  # method: .append()
tasks.insert(0, "Morning standup")              # method: .insert()
removed = tasks.pop()                           # method: .pop()
print(f"5. list      | Tasks: {tasks} | Popped: '{removed}' | len(): {len(tasks)}")

# 6. tuple (Sequence, Immutable) — Real-world: GPS coordinates
chennai_coords = (13.0827, 80.2707, 13.0827)
print(f"6. tuple     | Coords: {chennai_coords} | count(13.0827): {chennai_coords.count(13.0827)} | index(80.2707): {chennai_coords.index(80.2707)}")

# 7. range (Sequence, Lazy) — Real-world: Batch IDs / pagination
batch_ids = range(100, 105)                     # 100, 101, 102, 103, 104
print(f"7. range     | As list: {list(batch_ids)} | start: {batch_ids.start}, stop: {batch_ids.stop}, len(): {len(batch_ids)}")

# 8. dict (Mapping) — Real-world: Dealer / user profile record
user = {"name": "Praveen", "city": "Chennai", "role": "Data Engineer"}
user.update({"year": 2027})                     # method: .update()
print(f"8. dict      | get('city'): {user.get('city')} | keys(): {list(user.keys())} | get('missing', 'N/A'): {user.get('missing', 'N/A')}")

# 9. set (Set, Mutable) — Real-world: Unique skills / deduplication
skills_a = {"Python", "SQL", "BigQuery"}
skills_b = {"SQL", "Airflow", "Docker"}
skills_a.add("GCP")                             # method: .add()
print(f"9. set       | Union: {skills_a.union(skills_b)} | Common (intersection): {skills_a.intersection(skills_b)}")

# 10. frozenset (Set, Immutable) — Real-world: Fixed access permissions
admin_perms = frozenset(["read", "write", "delete"])
viewer_perms = frozenset(["read"])
print(f"10. frozenset| viewer issubset(admin): {viewer_perms.issubset(admin_perms)} | perms: {admin_perms}")

# 11. bool (Boolean) — Real-world: Pipeline status / feature flag
is_pipeline_ok = True
has_errors = False
print(f"11. bool     | ok and not errors: {is_pipeline_ok and not has_errors} | int(True): {int(is_pipeline_ok)}")

# ------------------------------------------------------------
# 12. bytes (Binary, Immutable) — Real-world: Network / API payload
# ------------------------------------------------------------
payload = "hello gcp".encode("utf-8")           # str -> bytes
print(f"12. bytes    | Raw: {payload} | upper(): {payload.upper()} | decode(): '{payload.decode('utf-8')}'")

# 13. bytearray (Binary, Mutable) — Real-world: Editable data buffer
buffer = bytearray(b"abc")
buffer.append(100)                              # ASCII 100 = 'd'
print(f"13. bytearray| Buffer: {buffer} | As text: '{buffer.decode()}'")

# 14. memoryview (Binary View) — Real-world: Zero-copy large file slice
mv = memoryview(b"DATA_STREAM")
print(f"14. memoryview| First 4 bytes: {mv[:4].tobytes()} | nbytes: {mv.nbytes}")

# 15. NoneType (None) — Real-world: Missing / optional API field
discount_code = None
print(f"15. NoneType | is None: {discount_code is None} | type: {type(discount_code).__name__}")


print("\n" + "=" * 60)
print("PART 2: TWO REAL-WORLD COMBINATION SCENARIOS")
print("=" * 60)

# ------------------------------------------------------------
# COMBINATION 1: Food Order Receipt
# Uses: list + dict + tuple + str + int + float + bool + None
# ------------------------------------------------------------
print("\n--- Combination 1: Food Order Summary ---")
order_items = [
    {"item": "Masala Dosa", "qty": 2, "price": 75.50},
    {"item": "Filter Coffee", "qty": 1, "price": 40.00},
]
delivery_coords = (13.0475, 80.2090)            # tuple (fixed location)
coupon = None                                   # None (no coupon applied)
is_paid = True                                  # bool

subtotal = sum(i["qty"] * i["price"] for i in order_items)
print(f"Items ordered : {[i['item'] for i in order_items]}")
print(f"Delivery GPS  : {delivery_coords}")
print(f"Coupon applied: {'None' if coupon is None else coupon}")
print(f"Subtotal      : Rs. {round(subtotal, 2)} | Paid: {is_paid}")


# COMBINATION 2: Data Pipeline Ingestion & Deduplication

# Uses: list + set + frozenset + dict + str + bytes + range

print("\n--- Combination 2: Pipeline Ingestion & Access Check ---")
raw_events = [b"  order_101 ", b"order_102", b"ORDER_101  ", b"order_103"]
allowed_roles = frozenset(["admin", "engineer"])
current_role = "engineer"

# Clean bytes -> str, then deduplicate with set
cleaned_ids = {event.decode("utf-8").strip().lower() for event in raw_events}
batch_summary = {
    "authorized": current_role in allowed_roles,
    "unique_records": sorted(cleaned_ids),
    "record_count": len(cleaned_ids),
    "batch_numbers": list(range(1, len(cleaned_ids) + 1)),
}
print(f"Batch Summary : {batch_summary}")