'''
numbers = [1, 2, 3, 4, 5]
for number in numbers:
    print("Число:", number)

count = 5
while count > 0:
    print("Счётчик:", count)
    count -= 1

for i in range(5):
    print(i)

fruits = ["яблоко", "банан", "вишня"]
for fruit in fruits:
    print("Фрукт:", fruit)

word = "Python"
for letter in word:
    print("Буква:", letter)

student_grades = {"Аня": 85, "Борис": 90, "Вика": 75}
for student, grade in student_grades.items():
    print(student, "получил(а)", grade)

unique_numbers = {10, 20, 30}
for number in unique_numbers:
    print("Число из множества:", number)

numbers = [10, 20, 30, 40, 50]
for number in numbers:
    print("Число:", number)

word = "Hello, Python!"
for letter in word:
    print("Буква:", letter)

my_friends = {"Ranel": 39, "Yuriy": 43, "Alex": 41}
for name, age in my_friends.items():
    print(name, ":" , age, "лет")


name = input("Введите ваше имя: ")
print("Привет,", name)


age = input("Сколько вам лет? ")
print("Через 5 лет вам будет", int(age) + 5)


number = int(input("Введите число: "))
print("Квадрат числа:", number ** 2)


try:
    number = int(input("Введите число: "))
    print("Квадрат числа:", number ** 2)
except ValueError:
    print("Ошибка: нужно вводить только числа!")

countdown = 5
while countdown > 0:
    print("Обратный отсчёт:", countdown)
    countdown -= 1  # Уменьшаем значение
print("Поехали!")

user_input = ""
while user_input != "да":
    user_input = input("Хотите выйти? (да/нет): ")
print("Вы вышли из программы.")

counter = 0
while True:
    print("Итерация:", counter)
    counter += 1
    if counter == 3:  # Завершаем бесконечный цикл
        break
number = 10
while number > 0:
    print("Обратный отсчет: ", number)
    number -=1
print("Цикл завершён!")

cod = ""
while cod != "12345":
    cod = input("Введите ваш код: ")
print("Доступ разрешен")

number = 1
while number <= 10:
    if number % 2 != 0:
        print("Нечетное число:", number)
    number += 1
print("Все нечётные числа от 1 до 10 выведены.")

for num in range(1, 10):
    if num == 5:
        break  # Завершение цикла
    print(num)

for num in range(1, 10):
    if num == 5:
        continue  # Пропуск числа 5
    print(num)

text = "Python"
for char in text:
    print(char)
'''
text = "Hello, Python!"
vowels = "aeiouAEIOU"
count = 0

for char in text:
    if char in vowels:
        count += 1

print("Количество гласных:", count)

numbers = [10, 25, 60, 42, 75, 30]
for number in numbers:
    if number > 50:
        print("Первое число больше 50:", number)
        break
else:
    print("В списке нет чисел больше 50")

for num in range(1,21):
    if num%3 == 0:
        continue
    print(num)

numbers = [10, 20, 30]
for number in numbers:
    square = number ** 2
    print(f"Квадрат числа {number} равен {square}")

day = 2
if day == 1:
    print("Сегодня понедельник")
elif day == 2:
    print("Сегодня вторник")
else:
    print("Сегодня выходной")
print("Имя\t\tДолжность\tЗарплата")
print("Иванов\tМенеджер\t50000")
print("Петров\tПрограммист\t70000")

for i in range(1, 5):
        # Вложенный цикл для сложения каждого числа с числом от 1 до 5
    for j in range(1, 5):
        print(f"{i} + {j} = {i + j}", end="\t")  # Результаты отображаются в строку
    print()  # Переход на новую строку после внутреннего цикла

numbers = [10, 0, 5, 2]

for num in numbers:
    try:
        result = 10 / num
        print(f"Результат деления: {result}")
    except ZeroDivisionError:
        print("Ошибка: Деление на ноль невозможно.")

data = ["123", "abc", "456", None]

for item in data:
    try:
        number = int(item)  # Попытка преобразования строки в число
        print(f"Число: {number}")
    except (ValueError, TypeError):
        print(f"Ошибка: {item} не удалось преобразовать в число.")

operations = [(10, 2), (5, 0), (8, "string"), (4, 2)]

for a, b in operations:
    try:
        result = a / b
        print(f"Результат: {result}")
    except ZeroDivisionError:
        print("Ошибка: Деление на ноль невозможно.")
    except TypeError:
        print(f"Ошибка: Неверный тип данных: {b}")

numbers = [10, 0, 5, "abc", 2]

for num in numbers:
    try:
        result = 100 / num
        print(f"Результат деления: {result}")
    except ZeroDivisionError:
        print("Ошибка: Деление на ноль невозможно.")
    except TypeError:
        print(f"Ошибка: Неверный тип данных")

data = ["123", "text", None, "456"]

for item in data:
    try:
        number = int(item)  # Попытка преобразования строки в число
        print(f"Число: {number}")
    except (ValueError, TypeError):
        print(f"Ошибка: {item} не удалось преобразовать в число.")

operations = [ (10, 5), (3, 0), (7, "str") ]

for a, b in operations:
    try:
        result = a / b
        print(f"Результат: {result}")
    except ZeroDivisionError:
        print("Ошибка: Деление на ноль невозможно.")
    except TypeError:
        print(f"Ошибка: Неверный тип данных: {b}")