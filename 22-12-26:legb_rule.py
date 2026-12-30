#LEGB Rule defines the order in which the interpreter searches for a variable name (scope resolution)


# --- G: Global
x = "Global x"

def outer_function():
    # --- E: Enclosing Scope ---
    x = "Enclosing x"
    
    def inner_function():
        # --- L: Local Scope ---
        x = "Local x"
        print("1. Inside inner_function (Local):", x)
    
    inner_function()
    print("2. Inside outer_function (Enclosing):", x)

# Run the functions
outer_function()
print("3. At module level (Global):", x)

# --- B: Built-in Scope ---
# 'len' is not defined in Local, Enclosing, 
#  Global, so Python finds it in Built-in
print("4. Using a Built-in function (len):", len(x))