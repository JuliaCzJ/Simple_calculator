#python calculator

operator = input("Enter an operator (+ - * /):  ")
num1 = float(input("Enter 1st number: "))
num2 = float(input("Enter 2nd number: "))

if operator == "+":
    result = num1 + num2
    print(f"Your result is {result}")
elif operator == "-":
    result = num1 - num2
    print(f"Your result is {result}")
elif operator == "*":
    result = num1 * num2
    print(f"Your result is {result}")
elif operator == "/":
    if num2 == 0:
        print("You cannot divide by zero")
    else:
        result = num1 / num2
        print(f"Your result is {result}")
else:
    print(f"{operator} is not valid.")
