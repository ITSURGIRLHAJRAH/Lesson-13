def add(P,Q):
    return P + Q
def subtract(P, Q):
    return P - Q

print("Please select the operation: ")
print("a. Add")
print("b. Subtract")

choice = input("Enter choice (a/ b): ")
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

if choice == 'a':
    print(num1, " + ", num2, " = ", add(num1, num2))
elif choice == 'b':
    print(num1, " - ", num2, " = ", subtract(num1, num2))
else:
    print("Invalid choice")