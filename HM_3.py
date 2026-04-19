
#Task_3,1 Найпростіший калькулятор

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
        print('you are stupid idiot is forbidden dividing by ZERO !!! try again')
else:
    print("incorrect action please try again")
print(result)

#Task_3,2 Перемістити елемент у списку
list = [1,2,3,4,5,6,7,8,9,'shift_me']
last_item = list.pop()
list.insert(0,last_item)
print(list)

#Task_3,3 Розділити один список на два списки

list = [1,2,3,4,5,6,7,8,9,10]
list_len = len(list)
if list_len % 2 == 0:
    new_list = [list[:list_len//2]] + [list[list_len//2:]]
elif list_len % 2 == 1:
    new_list = [list[list_len//2:]] + [list[:list_len//2]]
else:
    new_list = [[],[]]
print(new_list)
