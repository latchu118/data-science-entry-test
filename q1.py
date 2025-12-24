
def swap(x, y):
   
# Task1
# Swaps the values of x and y using only x and y as variables (numeric values).
# Returns -1 if inputs are not numeric, otherwise prints the swapped values.

    if not (isinstance(x, (int, float)) and isinstance(y, (int, float))):
        return -1
    else:
        # Swaping Algorithm
        x = x + y
        y = x - y
        x = x - y
        print(f"x is: {x}, y is: {y}")
        # The function implicitly returns None here, as there is no explicit return statement

#Task 2 
#Invoking the function with the specified scenarios:

# Scenario 1: "Apple", 10 (non-numeric input)
result1 = swap("Apple", 10)
if result1 == -1:
    print(result1)
	
# output will be
# ==============
# -1
# ==============


# Scenario 2: 9, 17 (numeric input)
# The function will print the swapped values directly
result2 = swap(9, 17)

# output will be
# ==============
# x is: 17, y is: 9
# ==============

