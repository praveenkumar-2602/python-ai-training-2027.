# def clean_rec:(raw_name):
# print("Raw Name:", raw_name) for clean

#     for item in items:
#         # Stage 1: Validate / Filter (Conditional).  
#                 if not item or item["status"] == "invalid":
#             print(f"[SKIP] Invalid item: {item}")
#             continue  # Skip to the next item

#    valid_items = [item  for item in items  if item and item.get("status") != "invalid"]

# scores = [92, 74, 58, 35]
# grades = []

# for s in scores:

#     if s >= 90:

#         grades.append("A")

#     elif s >= 70:

#         grades.append("B")

#     elif s >= 50:

#         grades.append("C")

#     else:

#         grades.append("Fail")
 
# scores = [92, 74, 58, 35]
# grades=[("A" if s>=90 else "B" if s>=80 else "C" if s>=70 else "D" if s>=60 else "F") for s in scores]
# print(grades)


# words = ["Python", "SQL", "python", "GenAI", "sql"]
# unique_lower = {w for w in words}
# print(unique_lower)



# Username Validator
# Write a program that takes a list of raw usernames and classifies each as Valid or Invalid (with the specific reason).
#  A valid username must: be 5–15 characters long, start with a letter, contain only alphanumeric characters or underscores (_), and contain no spaces. 
# Strip leading/trailing whitespace before checking.

# import re

# def valid_username(raw_name):

# user_name = raw_name.strip()

#if not (5 <=len(user_name)<=15):
#     return f"In-valid ({"username"}):must be bewteen 5 and 15 long."
# if " " is user_name:
#     return f"In-valid {"username"}): must not contain space."
# if not user_name[0].isalpha():
#     return f"In-valid {"username"}):must conatin letter"
# if not re.match[r"A-z-a-z-0-9_"]


# def valid_username(raw_list):
#     for raw in raw_list:
#         result=valid_username(raw)
#         print(f"f"Raw: {raw!r:<20} -> {result})


# Log Line Error Counter
# Given a multi-line string of server logs (each line formatted like 2026-12-23 | ERROR | Disk full or INFO | User logged in), 
# use a loop and string methods to count how many INFO, WARNING, and ERROR entries exist,
# and print a list of all unique error messages (trimmed and lowercased).
# eng_
# 1.use for lo0p for the count for iteration and 
# if the string contaisn error msg then append and insert into a variable 
# uisng the trim and lowe case of string methids make them eclenaer (i woud wrie afunction for which)



# Loop through scores
# If score is >= 50, append it to passed
# Print passed after the loop

# scores = [40, 85, 55, 30, 90]
# passed = []

# for s in scores:
#     if s >=50:passed.append(passed)
#     print(f"scores:passed")
# else:
#     print("fail")

# Given ages = [12, 25, 17, 30, 18, 10], write a for loop that counts how many ages are >= 18 into a variable called adults, 
# and prints adults at the end.
#  ages = [12, 25, 17, 30, 18, 10]
# adults=[]
# for a in ages:
#  if a >=18:adults.append(a)
#  print(F"{adults}")

#  (for a in ages if a>=18 adults+=)
# print(f"{adults}")

# Given nums = [1, 2, 3, 4, 5, 6, 7, 8],
# create big_nums with only the numbers > 4, and print big_nums.

# nums = [1, 2, 3, 4, 5, 6, 7, 8]
# big_nums=[]
# for n in nums:
#   if n > 4 :s
#        big_nums.append(n)

# print(f"{big_nums}") big_nums=[n for n in nums if n>4]
# words = ["python", "sql", "gcp", "airflow", "docker"]
# write Python code that:

# # 1. Prints the first item using indexing.
# # 2. Prints the last item using negative indexing (-1).
# # 3. Prints the list reversed using slicing ([::-1]).
# # Drop your 3 print(...) lines below!

# print(words[2])
# print(words[4])
# print(words[::-1])

# 1. Given colors = ["red", "blue", "red", "green", "blue", "red"]:
# • Use the frequency counter pattern above to create a dictionary color_counts that counts how many times each color appears.
# • Print color_counts.
# 2. Print set(colors) to see the unique colors only.

# colors = ["red", "blue", "red", "green", "blue", "red"]
# colour_counts={}
# for c in colors:
#     colour_counts[c]=colour_counts.get(c,0) + 1
   
# print(colour_counts)
#     # print(set(colors))

# Your Turn (Day 6 Drill — Type in VS Code)
# Write a function called count_evens(nums) that:
# 1. Takes a list of numbers nums.
# 2. Counts how many numbers in nums are even (n % 2 == 0).
# 3. returns the count (do not print inside the function).
# 4. Outside the function, call it with print(count_evens([1, 2, 3, 4, 5, 6])) — it should print 3.

# import datetime

# def count_even(nums):
#     count=0
#     for n in nums:
#         if n%2 ==0:
#             count+= 1
#     return count

# print(count_even([1, 2, 3, 4, 5, 6])) 
# # print(f"{count_even([1, 2, 3, 4, 5, 6])}")
# . Takes a list of strings words.
# 2. Creates a new empty list (e.g., result = []).
# 3. Loops through each single word in words and appends it to result only if its length is greater than 4 (len(word) > 4).
# 4. returns result (make sure it lines up with for, not inside the if!).
# 5. Outside the function, test it with:
# print(get_long_words(["cat", "python", "sql", "airflow", "go"]))

# (Expected output: ['python', 'airflow'])


# def long_words(item):
# result=[]
# for item in items:
#     if (len(item)>4):result.append(item)
#    return result
    

# long_words((["cat", "python", "sql", "airflow", "go"]))

# Write a function called count_items(items) that:
# 1. Takes a list of strings items.
# 2. Creates an empty dictionary counts = {}.
# 3. Loops through each single item in items and counts it using .get(item, 0) + 1.
# 4. returns counts (aligned with for).
# 5. Tests it with:print(count_items(["gcp", "sql", "gcp", "python", "sql", "gcp"]))


# def count_items(items):
#     counts={}
#     for item in items:
#         # counts[item]=counts.get(item,0) + 1 counts=[item for item in items +1]
#     return counts

# print(count_items(["gcp", "sql", "gcp", "python", "sql", "gcp"]))

# Write find_max(nums) without using max()
# Start with biggest = nums[0], loop with for n in nums:,
#  update if n > biggest, return biggest
# print(find_max([12, 45, 7, 89, 23]))  # Expected: 89

# def max_nums(nums):
#     max_num=nums[0]
#     for n in nums:
#         if n > max_num:
#           max_num = n
#           return max_num

# print(max_nums([12, 45, 7, 89, 23]))
# Remove duplicates with list(set(items)) and reverse with [::-1]
# print(unique_reversed([1, 2, 2, 3, 4, 4, 5]))

nums=[1, 2, 2, 3, 4, 4, 5]
unq_rev=nums(set(nums)::-1)
print(f"{unq_rev}")
