num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

nummod = num1 % num2
floordiv = num1 // num2

print(f"{num2} goes into {num1} {floordiv} times with a remainder of {nummod}")
