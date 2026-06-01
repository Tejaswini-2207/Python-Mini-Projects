num1 = float(input("Enter First Number:"))
num2 = float(input("Enter second Number:"))
op = input("Enter Operation(+,-,*,/):")
if op =="+":
    print("Result:",num1 + num2)
elif op == "-":
    print("Result:",num1 - num2)
elif op == "*":
    print("Result:",num1 * num2)
elif op == "/":
    print("Result:",num1 / num2)
else:
    print("Invalid Operation")
        