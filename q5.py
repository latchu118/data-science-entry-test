
def check_divisibility(num, divisor):
    
# Task 1
# Create a function to check if the number (num) is divisible by another number (divisor).
# Both num and divisor must be numeric.
# Return True if num is divisible by divisor, False otherwise.
    
    if not (isinstance(num, (int, float)) and isinstance(divisor, (int, float))):
        print("Both num and divisor must be numeric.")
        return False  # or raise a TypeError

    if divisor == 0:
        print("Divisor cannot be zero.")
        return False  # Division by zero is not well-defined for divisibility check

    # Use the modulo operator to check for divisibility
    return num % divisor == 0


# Task 2
# Invoke the function "check_divisibility" using the following scenarios:

# Scenario 1: 10, 2
result1 = check_divisibility(10, 2)
print(f"Is 10 divisible by 2? {result1}")
# output will be
# ==============
# Is 10 divisible by 2? True
# ==============


# Scenario 2: 7, 3
result2 = check_divisibility(7, 3)
print(f"Is 7 divisible by 3? {result2}")

# output will be
# ==============
# Is 7 divisible by 3? False
# ==============