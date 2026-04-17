#Task_1 Найпростіший калькулятор

first_number = int(input("please enter the first number: "))
second_number = int(input("please enter the second number: "))
action = input("please enter the action (+, -, *, /,): ")
result = 0
if action == "+":
    result = first_number + second_number
elif action == "-":
    result = first_number - second_number
elif action == "*":
    result = first_number * second_number
elif action == "/":
    if second_number != 0:
        result = first_number / second_number
    else:
        print('you are stupid idiot is forbidden dividing to ZERO !!! try again')
else:
    print("incorrect action please try again")
print(result)
