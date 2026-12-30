# # # def greet():

# # #     print("Hello, team!")
 
# # # # The wrapper (decorator)

# # # def add_banner(original_func):

# # #     def wrapper():

# # #         print("***** START *****")

# # #         original_func()          # Runs greet()

# # #         print("***** END *****")

# # #     return wrapper
 
# # # # Manually wrap greet

# # # # greet = add_banner(greet)

# # # greet()
 

# # # simple login using the decorator--

# # def login_requried(f1):
# #     def inner_fun(name,is_login):
# #         if is_login==False:
# #             print(f"[{name}] Kindly login!!")
# #             return
# #         return f1(name,is_login)
# #     return inner_fun


# # @login_requried
# # def home(name,is_login):
# #       print(f"[{name}] welcome to homepage") 

# # home("praveen",False)
# # home("kumar",True)

# # Write a decorator @announce that prints "Starting..." before any function runs and "Finished!" 
# # after it runs. Test it on a function greet(name).


# def announce(f1):
#   def inner(name):
#     print("starting")
#     result = f1(name)
#     print("finished")
#     retzurn result

#   return inner


# @announce
# def greet(name):
#   print(f"{name}, hello!")

# greet("praveen")


# Write a decorator @double_result that calls a function returning a number and 
# returns that number multiplied by 2. Test it on a function like get_price(price) or add(a, b).

# def double_result(f1):
#  def inner(num):
#     result=f1(num)
#     doubled=result * 2
#     return doubled
#  return inner

# @double_result
# def multi(num):
#   print(f"{num} mutlipl by 2")
#   return num
  
 
# multi(3)
# print(multi(3))

# --3>Write a decorator @only_positive for square(n) that prints "Enter a positive number" 
# and returns None if n <= 0; otherwise,
#  it runs square(n) and returns the result.

def only_positive(f1):
 def inner(n):
    result=n*n
    if n<=0:
      print("{it is a positive num}")
      return None
      return f1(n)
 return inner
 

 @only_positive
def numers(n):
return result

print(numers(12))
    