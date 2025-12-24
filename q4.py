
def string_reverse(s):
    
# Task 1
# Create a function that reverses a given string (s).
# s must be a string.
# Return the reversed string.
    
    if not isinstance(s, str):
        raise ValueError("Input must be a string")
    return s[::-1]

# Task 2
# Invoke the function "string_reverse" using the following scenarios:

# Invoke with "Hello World"
reversed_hello = string_reverse("Hello World")
print(f"'Hello World' reversed is: {reversed_hello}")

# Invoke with "Python"
reversed_python = string_reverse("Python")
print(f"'Python' reversed is: {reversed_python}")

# Example of error handling (optional, for demonstration)
try:
    string_reverse(123)
except ValueError as e:
    print(f"Error: {e}")


# output will be
# ==============
# 'Hello World' reversed is: dlroW olleH
# 'Python' reversed is: nohtyP
# Error: Input must be a string
# ==============