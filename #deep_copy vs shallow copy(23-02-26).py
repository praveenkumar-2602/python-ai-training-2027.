#deep_copy vs shallow copy

#ex-1
#  import copy
# import json

# original_list=[[1,2,3],[4,5,6],[7,8,9]]
# shallow=copy.copy(original_list)
# deep=copy.deepcopy(original_list)
# original_list[0][0]=100

# print("Original List:",original_list)
# print("Shallow Copy:",shallow)
# print("Deep Copy:",deep)



# import json
# #ex-2
# original_dict={"a":1,"b":{"c":2,"d":3}}
# shallow=json.loads(json.dumps(original_dict))
# deep=json.loads(json.dumps(original_dict))
# original_dict["b"]["c"]=100
# print("Original Dict:",original_dict)
# print("Shallow Copy:",shallow)
# print("Deep Copy:",deep)


# import copy. # shallow copy for adress refrence
# l=[1,2,[3,4]]
# shallow=copy.copy(l)
# for i in l:
#     print(id(i))

#use case--

# import copy

#  default_template={
#     "role":"member",
#     "notifications":{"mobile":True,"email":False,"sms":True,channeles:["in_app","web"]  
#                        }
# }
# def create_user(raw_name,raw_email,raw_channles):
#  profile=copy.deepcopy(default_template)
#  profile["user_name"]=raw_name.strip().title()
#  clean_email=raw_email.strip().lower()
#     profile["email"]=clean_email

#  if clean_email.endswith("@company.com"):
#         role="admin"
# allowed_channels=["mobile","email","in_app","web"]
#  for item in raw_channel.split(","):
#    channel= item.strip().lower()

#  if channel in allowed_channels and not in channel in profile["notification"]["channel"]:
#    profile["notification"]["channles"].append(channel)

#    if cahnnel=="sms"
#    profile["notification"]["channels"] =True

#    return profile

# # --- Creating two users with messy input ---
# user_a = create_user("  alice smith ", "ALICE@Company.COM  ", " SMS, slack, invalid_one, sms ")
# user_b = create_user("bob jones", "bob@gmail.com", "push, Email")

# print("User A:", user_a)
# print("User B:", user_b)
# print("Default Template (Untouched):", default_template)

# import copy
# #import json

# default_template = {
#     "role": "member",
#     "notifications": {
#         "mobile": True,
#         "email": False,
#         "sms": True,
#         "channels": ["in_app", "web"]  # nested list (to append)
#     }
# }

# def create_user(raw_name, raw_email, raw_channels):
#     profile = copy.deepcopy(default_template)
#     profile["user_name"] = raw_name.strip().title()
#     clean_email = raw_email.strip().lower()
#     profile["email"] = clean_email

#     if clean_email.endswith("@company.com"):
#         profile["role"] = "admin"  # update the dict key, not a loose variable

#     allowed_channels = ["mobile", "email", "in_app", "web", "sms"]
#     for item in raw_channels.split(","):  # split by comma, not space
#         channel = item.strip().lower()

#         if channel in allowed_channels and channel not in profile["notifications"]["channels"]:
#             profile["notifications"]["channels"].append(channel)

#             if channel == "sms":
#                 profile["notifications"]["sms"] = True

#     return profile  # aligned with the outer function body, NOT inside the for loop

# # --- Creating two users with messy input ---
# user_a = create_user("  alice smith ", "pk@Company.COM  ", " SMS, slack, invalid_one, sms ")
# user_b = create_user("bob jones", "sentry@gmail.com", "push, Email")

# print("User A:", user_a)
# print("User B:", user_b)
# print("Default Template (Untouched):", default_template)

# import copy
# def_temp={
#    "user-name":"member",
#    "email":false,
#    "phone":"",
#    "notification":{
#        "sms":True,
#        "eamil":True,
#     "sms":True
#    }
# }

# def username:
# updated_rec=copy.copy(def_temp)
# updated_rec=copy.deepcopy(def_temp)
# for item in user_name :

# if updated_rec != username 

# print("record tampoerd")

# else print("no update")

import copy
 
student1 = {"name": "Alice", "subjects": ["Maths", "Python"]}
student2 = copy.copy(student1)
 
student2["name"] = "Bob"
student2["subjects"].append("AI")
 
print(student1)
print(student2)
 