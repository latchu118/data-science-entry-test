def update_dictionary(dct, key, value):
    
# Task 1
# Create a function that updates a dictionary (dct) with a new key-value pair.
# If the key already exists in dct, print the original value, then update its value.
# Return the updated dictionary.
   
    if key in dct:
        print(f"Original value for '{key}': {dct[key]}")
    dct[key] = value
    return dct

# Task 2
# Invoke the function "update_dictionary" using the following scenarios:

# Scenario 1: Empty dictionary
dict1 = {}
key1 = "name"
value1 = "Alice"
updated_dict1 = update_dictionary(dict1, key1, value1)
print(f"Scenario 1 Updated Dictionary: {updated_dict1}")

# output will be
# ==============
# Scenario 1 Updated Dictionary: {'name': 'Alice'}
# ==============

print("-" * 20)

# Scenario 2: Key already exists
dict2 = {"age": 25}
key2 = "age"
value2 = 26
updated_dict2 = update_dictionary(dict2, key2, value2)
print(f"Scenario 2 Updated Dictionary: {updated_dict2}")

# output will be
# ==============
# Original value for 'age': 25
# Scenario 2 Updated Dictionary: {'age': 26}

# ==============