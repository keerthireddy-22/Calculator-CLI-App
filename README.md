# Calculator-CLI-App
A command-line calculator supporting basic arithmetic operations using Python.


1. Functions for Operations
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Division by zero is not allowed.")
    return a / b


Each function represents a basic math operation.

The divide function includes an error check to avoid division by zero.

✅ Why functions?

They make the code modular, reusable, and easier to maintain.

2. Calculator Loop
def calculator():
    print("Simple Calculator (supports +, -, *, /). Type 'exit' to quit.")
    while True:
        try:
            num1_input = input("Enter first number (or 'exit' to quit): ").strip()
            if num1_input.lower() == "exit":
                print("Goodbye!")
                break
            num1 = float(num1_input)

            op = input("Enter operator (+, -, *, /): ").strip()
            num2 = float(input("Enter second number: "))


while True: creates an infinite loop so the calculator runs repeatedly until the user exits.

User is prompted for:

First number (num1) → or type exit to quit.

Operator (op) → must be one of +, -, *, /.

Second number (num2).

strip() removes any accidental spaces in input.

Input is converted to float so it works with both integers and decimals.

3. Choosing the Operation
            if op == "+":
                result = add(num1, num2)
            elif op == "-":
                result = subtract(num1, num2)
            elif op == "*":
                result = multiply(num1, num2)
            elif op == "/":
                result = divide(num1, num2)
            else:
                print("Invalid operator. Please use +, -, *, or /.")
                continue

            print(f"Result: {result}")


Based on the operator entered:

Calls the corresponding function (add, subtract, etc.).

If an invalid operator is entered, it prints an error and goes back to the loop (continue).

The result is displayed using f-string formatting.

4. Error Handling
        except ValueError as e:
            print("Error:", e)


This block catches invalid inputs (like typing letters instead of numbers).

Also handles division by zero (from the divide function).

5. Entry Point
if __name__ == "__main__":
    calculator()


Ensures the program starts only when run directly (python calculator.py) and not when imported as a module.

🔹 Example Run
Simple Calculator (supports +, -, *, /). Type 'exit' to quit.
Enter first number (or 'exit' to quit): 10
Enter operator (+, -, *, /): *
Enter second number: 5
Result: 50
Enter first number (or 'exit' to quit): exit
Goodbye!

✅ Key Features

Functions → clean separation of logic.

Looping → keeps running until exit.

Error handling → prevents crashes on bad input.

User-friendly → prompts and messages are clear.
