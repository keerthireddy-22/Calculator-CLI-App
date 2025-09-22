#!/usr/bin/env python3
"""
calculator.py — A simple command-line calculator.

Objective:
- Support basic operations: addition, subtraction, multiplication, division.
- Run in a loop until user chooses to exit.

Tools:
- Python (run in terminal)
- Can be edited with VS Code or any text editor.

Usage:
$ python calculator.py
Enter first number: 10
Enter operator (+, -, *, /): *
Enter second number: 5
Result: 50
"""

# Functions for operations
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
        except ValueError as e:
            print("Error:", e)


if __name__ == "__main__":
    calculator()
