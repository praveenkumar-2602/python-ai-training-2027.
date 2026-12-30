# ## args  & kargs

# # def add(a,b):
# #  c=a+b
# #  print(c)
# #  return(c)

# # add(2,3,3)

# # def add(*args):
# #     c=0
# #     for i in args:
# #         c+=i
# #         return(c)


# #     add(2,3,3,4,5,6)


# ##task-1-day-7
# # answer = input("Enter answer status (full/partial/wrong): ").strip().lower()

# # if answer == "full":
# #     print("Prasanna answered correctly. Continue with Prasanna.")

# # elif answer == "partial":
# #     print("Prasanna gave a partial answer. Switch to harshitha.")

# # else:
# #     print("Prasanna gave a wrong answer. Switch to dhanesh.")
# #    print("Alekhya, the team needs to practice and understand the concepts well.")
    



# # prasanna = input("Prasanna, explain the concept: ")

# # if prasanna == "complete":
# #     print("Excellent Prasanna!")

# # elif prasanna == "partial":
# #     print("Good attempt Prasanna! give her hint .")
# #     print("Try explaining the missing concepts.")

# # else:
# #     print("Prasanna's answer is not convincing.")
# #     print("Passing the question to Harshitha and Dhanesh.")

# #     harshitha = input("Harshitha, can you answer? ")

# #     if harshitha == "complete":
# #         print("Excellent Harshitha! Let's move to the next topic.")

# #     else:
# #         dhanesh = input("Dhanesh, can you answer? ")

# #         if dhanesh == "complete":
# #             print("Excellent Dhanesh!")

# #         else:
          
# #             print("Alekhya, the team needs to practice")
# #             print("and understand the concepts well.")


# # print(user.get("city", "Not Provided"))  
# # fisrt_name = user.get("first_name", "Not Provided")
# # print(fisrt_name)

# # # 1. Safe lookup — NEVER crash on missing keys
# # print(user.get("city", "Not Provided"))   # "Not Provided" (no KeyError!)
 
# # # 2. Iterating cleanly
# # for key, value in user.items():
# #     print(f"{key} -> {value}")
 
# # # 3. Merging dicts (Python 3.9+)
# # defaults = {"active": True, "role": "Trainee"}
# # profile = defaults | user   # Right side ('user') wins on duplicate keys!


# # *args packs extra positional args into a TUPLE
# # **kwargs packs extra keyword args into a DICT

# # def create_profile(name, *skills, role="Intern", **metadata):
# #     return {
# #         "name": name,
# #         "role": role,
# #         "skills": list(skills),
# #         "meta": metadata,
# #     }
 
# # p = create_profile("Alice", "Python", "SQL", city="Chennai", batch=2026)
# # print(p)


# # What is the output of `def total(x, *args): return x + sum(args)` when called as `total(10, 20, 30)`?
# # Given `def info(**kwargs): return kwargs.get('role', 'Engineer')`, what does `info(name='Praveen')` return?

# # def show_everything(*args,**kwargs):
     
# #     print("Positional arguments:",type(args))
# #     print("Keyword arguments:", type(kwargs))

# # show_everything(1,3,name="Alice", city="Chennai")


# import pandas as pd

# def clean_records(raw_name):
   
#     return "".join(raw_name.split()).strip().title()

# df=pd.read_csv("input_csv")
#  df['cleaned_name'] = df['raw_name'].apply(clean_records)
# df.to_csv("output_csv", index=False)



# def run_pipeline(items):
#     processed = []

#     # Loop through each item entering the pipeline
#     for item in items:
#         # Stage 1: Validate / Filter (Conditional).  
       
#         #  valid_items = [item for item in items if item and item.get("status") != "invalid"]
        
#         if not item or item["status"] == "invalid":
#             print(f"[SKIP] Invalid item: {item}")
#             continue  # Skip to the next item

#         # Stage 2: Transform based on type (Conditional)
#         if item["type"] == "order":
#             if item["amount"] > 100:
#                 item["tier"] = "HIGH_VALUE"
#                 item["discount"] = 0.10
#             else:
#                 item["tier"] = "STANDARD"
#                 item["discount"] = 0.0
#         elif item["type"] == "refund":
#             item["tier"] = "REFUND"
#             item["amount"] = -abs(item["amount"])
#         else:
#             print(f"[WARN] Unknown type for {item['id']}, skipping.")
#             continue

#         # Stage 3: Safety check to stop pipeline on critical error
#         if item.get("critical_error"):
#             print(f"[ABORT] Critical error at item {item['id']}!")
#             break

#         processed.append(item)
#         print(f"[OK] Processed {item['id']} -> {item['tier']}")

#     return processed


# # Sample input data
# data = [
#     {"id": 1, "type": "order", "amount": 150, "status": "ok"},
#     {"id": 2, "type": "order", "amount": 50, "status": "invalid"},
#     {"id": 3, "type": "refund", "amount": 40, "status": "ok"},
#     {"id": 4, "type": "order", "amount": 80, "status": "ok"},
#     {"id": 5, "type": "unknown", "amount": 10, "status": "ok"},
# ]

# result = run_pipeline(data)
# print("\nFinal output:", result)



# names = ["Alice", "Bob", "Charlie"]
# ages = [25, 30, 35]

# zipped = zip(names, ages)
# print(list(zipped))  

# nums = [1, 2, 3, 4]
# rev = reversed(nums)
# print(list(rev))  # [4, 3, 2, 1]


# colors = ["red", "green", "blue"]
# enum = enumerate(colors, start=1)
# print(list(enum)) 


# gen = (x for x in range(1, 5))  # yields 1, 2, 3, 4

# print(sum(x for x in range(1, 5)))   # 10
# print(min(x for x in range(1, 5)))   # 1
# print(max(x for x in range(1, 5)))   # 4
# print(list(x for x in range(1, 5)))  # [1, 2, 3, 4]
# print(tuple(x for x in range(1, 5))) # (1, 2, 3, 4)
# print(set(x for x in range(1, 5)))   # {1, 2, 3, 4}

# print(any([False, True, False]))     # True
# print(all([True, True, False]))      # False
