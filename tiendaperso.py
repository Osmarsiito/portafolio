#Calculator.
import sys

def calculator():
    
    try:
        number1 = float(input("Number 1?: "))
        number2 = float(input("Number 2?:  "))
        operation = input("Which operation would you like to do? +, -, /, //(no float), x: ")
    except ValueError:
        print("Please give us a number")
        sys.exit()

    if operation == "+":
        result = number1 + number2
        print(f"The result is: {result:.3f}")
    elif operation == "-":
        result = number1 - number2
        print(f"The result is: {result:.3f}")
    elif operation == "/":
        if number2 == 0:
            print("Error: You cannot divide 0!")
            sys.exit()
        else:
            result = number1 / number2
        print(f"The result is: {result:.3f}")
    elif operation == "//":
        if number2 == 0:
            print("Error: You cannot divide 0!")
            sys.exit()
        else:
            result = number1 // number2
        print(f"The result is: {result:.3f}")
    elif operation == "x":
        result = number1 * number2
        print(f"The result is: {result:.3f}")
    else:
        print("Please do a valid operation!!")
        sys.exit()
calculator()