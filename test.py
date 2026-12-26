def add(num1, num2):
    return num1 + num2

def subtract(num1, num2):
    return num1 - num2

def multiply(num1, num2):
    return num1 * num2

def divide(num1, num2):
    return num1 / num2

try:

    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))


    choice = input("Enter operation (+, -, *, /): ")

    if choice == '+':
        print(add(num1, num2))
    elif choice == '-':
        print(subtract(num1, num2))
    elif choice == '*':
        print(multiply(num1, num2))
    elif choice == '/':
        print(divide(num1, num2))
    else:
        print("Invalid operation.")


except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")   

except ValueError:
    print("Error: Invalid input. Please enter numeric values.") 