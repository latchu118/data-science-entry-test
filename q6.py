
def find_first_negative(lst):
    
# Task 1
# Create a function that finds the first negative number in a list (lst).
# Return the first negative number if found, otherwise return "No negatives".
# Use a while loop to implement this.
 
    # Initialize an index for the while loop
    index = 0
    # Get the length of the list to use in the loop condition
    length = len(lst)

    while index < length:
        # Get the current element
        element = lst[index]
        # Try to convert the element to an integer, as some inputs are strings
        try:
            number = int(element)
            # Check if the number is negative
            if number < 0:
                # Return the first negative number found
                return number
        except ValueError:
            # If conversion fails (e.g., non-numeric string), just continue to the next element
            pass

        # Increment the index
        index += 1

    # If the loop finishes without finding a negative number, return "No negatives"
    return "No negatives"

# Task 2 
# Invoke the function "find_first_negative" using the following scenarios:

# Scenario 1-> [3, 5, -1, 7, -2, 8]
list1 = [3, 5, "-1", 7, "-2", 8]
result1 = find_first_negative(list1)
print(f"List 1: {list1}")
print(f"First negative number: {result1}")

# output will be
# ==============
# List 1: [3, 5, '-1', 7, '-2', 8]
# First negative number: -1
# ==============

print("-" * 20)

# Scenario 2-> [2, 10, 7, 0]
list2 = [2, 10, 7, 0]
result2 = find_first_negative(list2)
print(f"List 2: {list2}")
print(f"First negative number: {result2}")

# output will be
# ==============
# List 2: [2, 10, 7, 0]
# First negative number: No negatives
# ==============