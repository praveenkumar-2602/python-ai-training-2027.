"""
Task 05: December 1-30 Records - Extract Saturday & Sunday 
"""

days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
december_records = [
    f"Dec {day:02d} ({days[(day - 1) % 7]})" for day in range(1, 31)
]

# Monday is index 0, so Saturday is index 5 and Sunday is index 6 (step = 7)
saturdays = december_records[5::7]
sundays = december_records[6::7]

print("Saturdays:", saturdays)
print("Sundays  :", sundays)

weekend_records = sorted(saturdays + sundays)
print("\nAll Weekend Records (Sat & Sun):")
for record in weekend_records:
    print(" ", record)