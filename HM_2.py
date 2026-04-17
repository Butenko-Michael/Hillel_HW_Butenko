#Task_1 (Квадрат числа)
number_sq = int(input("please enter the number which need to square: "))
print (number_sq ** 2)

#Task_2 (“Середнє трьох чисел”)
number_1 = int(input("please enter the first number: "))
number_2 = int(input("please enter the second number: "))
number_3 = int(input("please enter the third number: "))
average = (number_1 + number_2 + number_3) / 3
print(average)

#Task_3 (“Перетворення хвилин у години”)
minutes = int(input("please enter the minutes: "))
print(f'Hours and minutes: {divmod(minutes,60)}')

#Task_4 (“Розрахунок знижки”)
price = int(input("please enter the price: "))
discount = int(input("please enter the discount: "))
final_price = price - (price * discount / 100)
print(f'Остаточна ціна: {final_price}')

#Task_5 (“Остання цифра числа”)
last_digit = int(input("please enter the numbers: "))
last_digit = last_digit % 10
print(f'Остання цифра числа: {last_digit}')

#Task_6 (“Периметр прямокутника”)
length = int(input("please enter the length: "))
width = int(input("please enter the width: "))

p_rectangle = 2 * (length + width)
print(f'Периметр прямокутника дорівнює: {p_rectangle}')

#Task_7
number = int(input("Please enter 4 digits: "))
number_1, rest = divmod(number, 1000)
number_2, rest = divmod(rest, 100)
number_3, number_4 = divmod(rest, 10)
print(number_1)
print(number_2)
print(number_3)
print(number_4)
