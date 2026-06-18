num1 = float(input("Enter a number: "))
operator = input("Enter an operator: ")
num2 = float(input("Enter a second number: "))
answer = 0

if operator == "+":
    answer = num1 + num2
elif operator == "-":
    answer = num1 - num2
elif operator == "*":
    answer = num1 * num2
elif operator == "/":
    if num2 == 0:
        print("Cannot divide by zero.Answer is equal to infinite")
    else:
        answer = num1 / num2
else:
    print("You have entered an invalid operator")

print(int(answer))