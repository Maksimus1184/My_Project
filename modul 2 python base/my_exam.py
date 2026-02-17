from itertools import count
from types import new_class

a = 1
b = 5
print(a+b)

a = 1
b = 5
print(a-b)

a = 1
b = 5
print(a*b)

a = 6
b = 5
print(b/a)

a = 6
b = 5
if a>b:
    print("Число:", a, "больше числа:",b)
elif a<b:
    print("Число:", a, "меньше числа:", b)
else:
    print("Число:", a, "равно числу:", b)

a = 2
b = 3
c = 10

print("Сумма больше третьего?", a + b > c)
print("Произведение меньше третьего?", a * b < c)
'''
number = int(input("Введите число:"))
if 10 <= number <= 20:
    print("Число:", number, "входит в диапазон 10-20")
else:
    print("Число:", number, "не входит в диапазон 10-20")


a = float(input("Введите первое число: "))
b = float(input("Введите второе число: "))
operation = input("Введите операцию (+, -, *, /, %, //, **): ")

# Калькулятор
if operation == "+":
    print("Результат:", a + b)
elif operation == "-":
    print("Результат:", a - b)
elif operation == "*":
    print("Результат:", a * b)
elif operation == "/":
    if b != 0:
        print("Результат:", a / b)
    else:
        print("Ошибка: Деление на 0")
elif operation == "%":
    print("Результат:", a % b)
elif operation == "//":
    print("Результат:", a // b)
elif operation == "**":
    print("Результат:", a ** b)
else:
    print("Ошибка: Неверная операция")

'''

text = "Python is awesome!"
print(text.upper())
new_text = text.replace("awesome", "amazing")
print(new_text)

text_1 = "Hello,"
text_full = f"{text_1}Python!"
print(text_full)
print(text_full[0:5])
print(text_full[::2]) # символы через 1

pi = 3.14159
rounded_pi = round(pi,2)
print(rounded_pi)

quote = "Python is easy and powerful!"
new_text = quote.replace("easy","fun").replace( "powerful", "versatile")
print(new_text)

name = "Alice"
age = 25
string = f"{name} is {age} years old."
print(string)

# Исходная строка
data = "Price: 1234.5678 USD"
# Извлечение числовой части
number_part = float(data[6:14])
# Округление числа
rounded_number = round(number_part, 2)
# Формирование новой строки
result = "Rounded price: " + str(rounded_number) + " USD"
print(result)

fruits = ["apple", "banana", "cherry", "date"]
fruits.append("kiwi")
fruits.remove("banana")
print(fruits)

person = {"name": "Alice", "age": 25, "city": "New York"}
person ["age"] = 26
person ["profession"] = "engineer"
print(person)

numbers = (10, 20, 30, 40, 50)
print(numbers[1])

colors = {"red", "blue", "green"}
colors.add("yellow")
colors.remove("blue")
colors.add("red")
print(colors)

r = range(1,21)
r_list = list(r)
print(r_list)
sum_r = sum(r_list)
print(sum_r)
for num in r_list:
    if num % 3 == 0:
        print(num)

for num in range (1,11):
    print(num)

count = 10
while count >0:
    print("Обратный отсчет:", count)
    count -= 1
print("Счёт завершён!")


for i in range(1, 11):
    result = 5 * i
    print(f"5 x {i} = {result}")


# Товары в магазине гоблина
goblin_shop = {
    "Зелье лечения": 100,
    "Зелье маны": 80,
    "Свиток скорости": 150,
    "Артефакт магии": 300
}

# Ввод данных от игрока
item = input("Что хотите купить? ")
quantity = int(input("Сколько хотите купить? "))

# Проверка наличия товара
if item in goblin_shop:
    total_price = goblin_shop[item] * quantity
    print(f"Изначальная стоимость: {total_price} золотых")

    # Применение скидки
    if total_price > 500:
        total_price *= 0.8  # Скидка 20%
        print("Гоблин говорит: 'Твоя скидка 20%! Покупай быстрее, пока я не передумал!'")

    print(f"Итоговая стоимость: {total_price:.2f} золотых")
else:
    print("Гоблин говорит: 'У меня такого нет, попробуй в другом месте!'")




