import math

try:
    # Ask the user to enter two numbers.
    first_number = float(input("Enter the first number: "))
    second_number = float(input("Enter the second number: "))

    # Reject NaN and positive or negative infinity.
    if not math.isfinite(first_number) or not math.isfinite(second_number):
        print("Please enter finite numbers (not NaN or Infinity).")
    else:
        # Multiply the numbers together.
        product = first_number * second_number

        # Display the multiplication result.
        print("Result:", product)
except ValueError:
    # Show a friendly message if either input is not a valid number.
    print("Please enter valid numbers, such as 3 or -2.5.")
