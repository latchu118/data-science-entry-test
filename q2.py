def find_and_replace(lst, find_val, replace_val):
    
#  Task 1
# Create a function that searches for all occurrences of a value (find_val) in a given list (lst) and 
# replaces them  with another value (replace_val).
# lst must be a list.
# Return the modified list.
    
    if not isinstance(lst, list):
        # Optional: Add error handling for non-list input
        raise ValueError("The 'lst' argument must be a list.")
    
    # Use a list comprehension to create a new list with replacements
    modified_list = [replace_val if item == find_val else item for item in lst]
    return modified_list

# Task 2 - Invoke the function "find_and_replace" using the following scenarios:

# ---------------Scenario 1-------------------
list1 = [1, 2, 3, 4, 2, 2]
find_val1 = 2
replace_val1 = 5
result1 = find_and_replace(list1, find_val1, replace_val1)
print(f"Original list: {list1}")
print(f"Scenario 1 Result: {result1}")
# output will be
# ==============
# [1, 5, 3, 4, 5, 5]
# ==============


print("-" * 20)

# --------------- Scenario 2------------------
list2 = ["apple", "banana", "apple"]
find_val2 = "apple"
replace_val2 = "orange"
result2 = find_and_replace(list2, find_val2, replace_val2)
print(f"Original list: {list2}")
print(f"Scenario 2 Result: {result2}")

# output will be
# ==============
#["orange", "banana", "orange"]
# ==============