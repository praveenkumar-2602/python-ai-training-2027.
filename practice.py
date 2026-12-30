# word="praveen"
# non repatingv] char

# def unq_val(item):
#         items=[]
# for item  in words: word.append(item)
#      if item == items:
#              item.append
\

# word="praveen"

# a = [1,2,3,4,5,6,7]
# b = [3,4,7,10,1,2]

# num=[]

# for i in a:
#     if i not in num:
#     num.append(i)
# for i in b:
#     if  i not in num:
#      num.append(i)
# print(num)    

# write a funtiom for evne/odd 

# def odd_even(*num):
#     odd=[]
#     even=[]
#     for i in num :
#         if i % 2 ==0:
#             even.append(i)
#         else :
#             odd.append(i)
#     return even,odd


# print(odd_even(1,2,3,8,0))

# # max number
# def max_num(*num):
#     result=[]
#     result.append(max(num))
#     return result
# print(max_num(100,200,300,400,400))
#     # for i in num :max(num).append(result)
#     # print(list)
      

# 3. FizzBuzz — Print 1–100; replace multiples of 3 with Fizz, 5 with Buzz, both with FizzBuzz.
# • Example: 3 -> Fizz; 5 -> Buzz; 15 -> FizzBuzz
# • Hint: Check multiples of 15 first

def fizzbuzz(num=100):
  result=[]
# if not isinstance(num, int) or isinstance(num, bool):
#     return "Error: Please enter an integer only."

# for i in range(1 ,num+1):
#          if i % 15 == 0:
#           result.append("fizzbuzz")
#          elif i% 3==0:
#           result.append("fizz")   
#          else :i% 5==0
#          result.append("buzz")
#  return result

# print(fizzbuzz(44.4))


# books = ["Page 1", "Page 2", "Page 3"]   # Iterable (the book)
 
# bookmark = iter(books)                   # Iterator (starts BEFORE Page 1)
 
# print(next(bookmark))   # Gives "Page 1"  (bookmark moves to Page 1)
# print(next(bookmark))   # Gives "Page 2"  (bookmark moves to Page 2)
# print(next(bookmark))   # Gives "Page 3"  (bookmark moves to Page 3)
# print(next(bookmark))   # Nothing left! Raises StopIteration


# generator
# def make_numbers():
#     print("  [Step A] Function woke up! Preparing 1...")
#     yield 1
 
#     print("  [Step B] Function resumed! Preparing 2...")
#     yield 2
 
#     print("  [Step C] Function resumed! Preparing 3...")
#     yield 3
 
#     print("  [Step D] No more yields left!")
 
# # 1. Calling the function does NOT run a single line inside it!
# gen = make_numbers()
# print("Generator created:", gen)
 
# # 2. First next() -> runs until the FIRST yield, then FREEZES
# print("Got:", next(gen))
 
# # 3. Second next() -> wakes up AFTER yield 1, runs until yield 2, then FREEZES
# print("Got:", next(gen))
 
# # 4. Third next() -> wakes up AFTER yield 2, runs until yield 3, then FREEZES
# print("Got:", next(gen))


# List Comprehension — EAGER (builds ALL items right now, uses lots of RAM)

# squares_list = [x * x for x in range(1_000_000)]
# print(squares_list)
 
# Generator Expression — LAZY (does NOT calculate anything yet, uses ~200 bytes)

# squares_gen = (x * x for x in range(1_000_000))
# print(squares_gen)

# import sys
 
# # List Comprehension (Eager — builds all 1,000,000 items in RAM immediately)
# list_comp = [x * x for x in range(1_000_000)]
 
# Generator Expression (Lazy — builds a tiny recipe object, ~200 bytes!)
# gen_expr = (x * x for x in range(1_000_000))
 
# print("List size (bytes):", sys.getsizeof(list_comp))  # ~8,448,728 bytes (~8.4 MB)
# print("Gen size  (bytes):", sys.getsizeof(gen_expr))   # ~200 bytes!

# for i in range (1,100):


# for pagination
import sys
def pagination(request_url):
  page=1

  while true:
    response=requests.get(request_url,parms{"page":1,"limit"=100})
    response.raise_for_status()
    payload=response.json()
    items=payload.get("data",[])
    if not items:
      break
    for user in items:
      yeild user

    if not payload.get("has_more"):
            break

        page += 1
    
    for user in fetch_all_users("https://api.example.com/users"):
    print(user["name"])
    if user["email"] == "target@example.com":
        print("Found them! Stopping early.")
        break






