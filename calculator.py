#Develop a basic calculator that can perform four primary arithmetic operations: addition, subtraction, multiplication, and division.
#objective- Create functions for each operation.Take two inputs from the user and allow them to selectthe desired operation. Handle division by zero with appropriate error message. 

def add(x, y):
    """Return the sum of x and y"""
    return x + y

def subtract(x, y):
    """Return the difference of x and y"""
    return x - y

def multiply(x, y):
    """Return the product of x and y"""
    return x * y

def divide(x, y):
    """Return the quotient of x and y, handle division by zero"""
    if y == 0:
        return "Error: Division by zero is not allowed."
    return x / y

def calculator():
    """Main calculator function with loop for multiple calculations"""
    print("Welcome to basic calculator!")

    while True:
        print("\nSelect the desired operation:")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")

        choice = input("Enter your choice (1/2/3/4): ")
        if choice not in ['1', '2', '3', '4']:
            print("Invalid choice. Please try again.")
            continue

        try:
            num1 = float(input("Enter the first number: "))
            num2 = float(input("Enter the second number: "))
        except ValueError:
            print("Invalid input. Please enter numeric values.")
            continue

        if choice == '1':
            print("Result:", add(num1, num2))
        elif choice == '2':
            print("Result:", subtract(num1, num2))
        elif choice == '3':
            print("Result:", multiply(num1, num2))
        elif choice == '4':
            print("Result:", divide(num1, num2))

        # Ask user if they want to calculate again
        again = input("\nDo you want to calculate again? (yes/no): ")
        if again.lower() != "yes":
            print("Thank you!")
            break

# Run the calculator only if this script is executed directly
if __name__ == "__main__":
    calculator()
