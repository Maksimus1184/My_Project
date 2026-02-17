from operator import index
from tabnanny import check

number = -5
result = "Положительное" if number > 0 else "Отрицательное или равно нулю"
print(result)

total = 200
price = 5
end_price = total*price

if end_price > 10000:
    print(f"Сумма с учетом скидки {end_price-(end_price*0.2)}")
elif end_price > 5000:
    print(f"Сумма с учетом скидки {end_price-(end_price*0.1)}")
else:
    print(f"Сумма:{end_price}")

password = "qwerty123"  # Правильный пароль
input_password = ""  # Пароль, введенный пользователем

if input_password == "":
    print("Нужен пароль")
elif input_password == password:
    print("Доступ разрешен")
else:
    print("Неверный пароль")

numbers = [1, 2, 3, 4, 5]
sum_of_numbers = sum(numbers)
print(sum_of_numbers)

nums = [3, 4, 11, 4, 4]
nums[2] = 100
print(nums[2])
print(nums)

numbers = []  # Создаем пустой список

for i in range(1, 101, 3):  # Создаем последовательность чисел от 1 до 100 с шагом 3
    numbers.append(i)  # Добавляем каждое число в список

print(numbers)

my_restourante = {
	"Соус": 100,
	"Сыр": 150,
	"Борщ": 250
	}
my_restourante["Карпачо"] = 1500
print(my_restourante)
my_restourante["Карпачо"] = 1100
print(my_restourante)

products = {"яблоко": 100, "банан": 50, "апельсин": 70}
order = "черри"
if order in products:
    print(products["яблоко"])
else:
    print("у нас нет такого товара")

for i in range(1, 6):
    square = i ** 2
    print(f"Квадрат числа {i} равен {square}")

n = 5
sum_of_numbers = 0
for i in range(1, n + 1):
    sum_of_numbers += i
print(f"Сумма чисел от 1 до {n} (for): {sum_of_numbers}")

for i in range(10, 0, -1):
    print(i)

fruits = ["яблоко", "банан", "груша"]
print(fruits[0])
print(fruits[1])
print(fruits[2])

numbers = [3, 8, 1, 9, 4]
# Предполагаем, что первый элемент - максимальный изначально
max_number = numbers[0]
for number in numbers:
    if number > max_number:
        max_number = number
print("Максимальное число:", max_number)

products = {"яблоко": 100, "банан": 50, "апельсин": 70}
total = sum(products.values())
print(total)

count = 0
while count < 11:
    print("Число:", count)
    count += 1

n = 5
sum_of_numbers = 0
i = 1
while i <= n:
    sum_of_numbers += i
    i += 1
print(f"Сумма чисел от 1 до {n}: {sum_of_numbers}")

nums = [2, 7, 4, 9, 6, 5]
i = 0  # Индекс элемента, который мы будем проверять

while i < len(nums):
    if nums[i] % 2 == 0:  # Проверяем, является ли число четным
        nums.pop(i)  # Удаляем четное число по индексу
        # После удаления элемента, индекс не увеличиваем!  Элементы смещаются влево.
    else:
        i += 1  # Если число нечетное, переходим к следующему элементу

print(nums)

import copy

a = [1, 2, 3]
b = copy.deepcopy(a)  # Создает глубокую копию списка a
b[0] = 100
print("a:", a)
print("b:", b)
print("id(a):", id(a))
print("id(b):", id(b))

time_seconds = 3661  # Задайте переменную time

# Расчет часов, минут и секунд
hours = time_seconds // 3600  # Целочисленное деление для получения часов
minutes = (time_seconds % 3600) // 60  # Остаток от деления на 3600, деленный на 60
seconds = time_seconds % 60  # Остаток от деления на 60
print(f"{hours} час {minutes} минута {seconds} секунда")