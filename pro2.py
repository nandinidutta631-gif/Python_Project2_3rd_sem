# Simple Calculator

print("Simple Calculator")
print("Operators: +  -  *  /  **")

while True:
    operator = input("\nEnter operator (or q to quit): ")

    if operator == "q":
        print("Goodbye!")
        break

    if operator not in ["+", "-", "*", "/", "**"]:
        print("Error: Invalid operator.")
        continue

    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        if operator == "+":
            result = a + b
        elif operator == "-":
            result = a - b
        elif operator == "*":
            result = a * b
        elif operator == "/":
            result = a / b
        else:
            result = a ** b

        print("Result:", result)

    except ZeroDivisionError:
                print("Error: Cannot divide by zero.")
    except ValueError:
        print("Error: Please enter numbers only.")

    
