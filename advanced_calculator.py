"""A simple menu-driven calculator."""


def main():
    while True:
        print("\nAdvanced Calculator")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Exit")

        choice = input("Select an operation (1-5): ").strip()

        if choice == "5":
            print("Goodbye!")
            break

        if choice not in {"1", "2", "3", "4"}:
            print("Invalid choice. Please select a number from 1 to 5.")
            continue

        try:
            first_number = float(input("Enter the first number: "))
            second_number = float(input("Enter the second number: "))
        except ValueError:
            print("Invalid input. Please enter numeric values.")
            continue

        if choice == "1":
            result = first_number + second_number
            operation = "+"
        elif choice == "2":
            result = first_number - second_number
            operation = "-"
        elif choice == "3":
            result = first_number * second_number
            operation = "*"
        else:
            if second_number == 0:
                print("Cannot divide by zero. Please try again.")
                continue
            result = first_number / second_number
            operation = "/"

        print(f"{first_number} {operation} {second_number} = {result}")


if __name__ == "__main__":
    main()
