num1 = int(input("Enter first number: "))
operator = input("Enter operator (e.g +, -, *, /): ")
num2 = int(input("Enter second number: "))

if operator == "+":
    print(num1 + num2)
elif operator == "*":
    print(num1 * num2)
elif operator == "-":
    print(num1 - num2)
else:
    print(num1 / num2)
