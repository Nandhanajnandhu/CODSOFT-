print("Simple Calculator")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")

cho = input("Enter your choice (1/2/3/4): ")

n1 = float(input("Enter first number: "))
n2 = float(input("Enter second number: "))

if cho == "1":
    print("Result:", n1 + n2)

elif cho == "2":
    print("Result:", n1 - n2)

elif cho == "3":
    print("Result:", n1 * n2)

elif cho == "4":
    if n2 == 0:
        print("Cannot divide by zero")
    else:
        print("Result:", n1 / n2)

else:
    print("Invalid choice")