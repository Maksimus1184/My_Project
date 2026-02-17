from itertools import count


def say_hello():
    print("Привет!")
    print("Это простая функция.")

say_hello()  # Вызываем функцию

def greet(name):
    print("Привет, " + name + "!")
    print("Рад тебя видеть")

greet("Иван")
greet("Мария")

def print_user_info(name, age, city):
    print(f"Имя: {name}")
    print(f"Возраст: {age}")
    print(f"Город: {city}")

print_user_info("Алексей", 30, "Москва")

def say_hello():
    print("Hello, world!")

say_hello()

def greet_user(name):
    print("Привет," + name + "!")

greet_user("Валентина")
greet_user("Константин")

def sum_numbers(a, b):
    print(a+b)

sum_numbers(2,3)
sum_numbers(7,8)

def is_even(number):
    if number%2 == 0:
        print("Число четное")
    else:
        print("Число нечетное")

is_even(3)
is_even(4)
is_even(0)

def rectangle_area(width, height):
    if width>=0 and height>=0:
        print(f"Площадь треугольника равна:", 1/2*width*height)
    else:
        print("Некорректные значения")
rectangle_area(2,3)
rectangle_area(-2,3)

def format_address(city, street, house_number, apartment=None):
    address = f"{city}, ул. {street}, д. {house_number}"
    if apartment is not None:
        address += f", кв. {apartment}"
    print(address)

format_address("Москва", "Тверская", 10)
format_address(city="Санкт-Петербург", street="Невский проспект", house_number=28) #Именованные аргументы
format_address("Киев", "Крещатик", 5, 12) #Позиционные аргументы, apartment = 12
format_address("Одесса", house_number=15, street="Дерибасовская") #Комбинирование позиционных и именованных

def greet_person(name, age):
    print(f"Привет, {name}! Тебе {age} лет.")

# Проверка с позиционными аргументами:
greet_person("Иван", 30)
greet_person("Мария", 25)

# Проверка с именованными аргументами:
greet_person(name="Петр", age=40)
greet_person(age=22, name="Елена")  # Порядок именованных аргументов не важен

def circle_area(r, pi=3.14159):
    area = pi * r**2
    print(area)

circle_area(2)
circle_area(2, 5)

def book_info(title, author, year, genre="Неизвестно"):
    book = f"Название книги {title} , автор {author}, год издания {year}"
    if genre != "Неизвестно":
        book += f"Жанр книги {genre}"
    print(book)

book_info("Война и Мир", "Лев Толстой", "1965", "Роман")
book_info (year = 1965, author="Лев Толстой", title="Война и Мир", genre = "Роман")
book_info(year = 1965, author="Лев Толстой", title="Война и Мир")


def convert_currency(amount, rate, from_currency="USD", to_currency="EUR"):
    result = f"После конвертации {amount} {from_currency} в {to_currency} вы получите {amount*rate} {to_currency}"
    print(result)

convert_currency(200, 0.35)
convert_currency(300, 0.35, from_currency= "THB", to_currency="BTC")

def add(x, y):
    result = x + y
    return result  # Возвращаем сумму

sum_of_numbers = add(5, 3)  # Вызываем функцию и сохраняем результат в переменной
print(sum_of_numbers)  # Вывод: 8

another_sum = add(-1, 10)
print(another_sum) # Вывод: 9

print(add(2,7)) # Вывод: 9 - можно сразу напечатать результат

def is_even(number):
    if number % 2 == 0:
        return True  # Возвращаем True, если число четное
    else:
        return False # Возвращаем False, если число нечетное

print(is_even(4))   # Вывод: True
print(is_even(7))   # Вывод: False

if is_even(19): #Функция возвращает булевое значение, которое можно использовать в условии
    print('Число 19 четное')
else:
    print('Число 19 нечетное') #Этот код не выполнится

def do_something():
    print("Функция выполняет какие-то действия.")
    return  # Возвращаем None

result = do_something()
print(result)  # Вывод: None

def another_function():
    print('Тут тоже что то происходит')
    #return не указан. В таком случае функция тоже вернет None

result2 = another_function()
print(result2) # Вывод: None

def max_of_two(a, b):
    if a-b > 0:
        max_number = a
    elif a-b < 0:
        max_number = b
    else:
        print( "Числа равны друг другу")
    return (max_number)

print(max_of_two(6, 3))  # Должно вывести: 10
print(max_of_two(10, 133))   # Должно вывести: 15
print(max_of_two(-100, -5))  # Должно вывести: -1

def string_length(s):
    length = len(s)
    return (length)
print(string_length("Hello"))  # Должно вывести: 5
print(string_length("Python is fun"))  # Должно вывести: 13
print(string_length(""))  # Должно вывести: 0

def my_function():
    local_variable = 10  # Локальная переменная
    print(local_variable)

my_function()  # Вывод: 10
#print(local_variable)  # Ошибка! NameError: name 'local_variable' is not defined

global_variable = 20  # Глобальная переменная

def my_function():
    print(global_variable)

my_function()       # Вывод: 20
print(global_variable)  # Вывод: 20

global_variable = 20

def modify_global():
    global global_variable  # Объявляем, что хотим использовать глобальную переменную
    global_variable = 30

modify_global()
print(global_variable)  # Вывод: 30

def calculate_delivery_cost(weight, distance, fragile=False):

    basic_cost = (10 * weight) + (5 * distance)
    total_cost = basic_cost

    if fragile:
        total_cost *= 1.5

    total_cost = max(total_cost, 200)  # Применяем минимальную стоимость

    return total_cost

# Примеры использования:
print(calculate_delivery_cost(5, 20))  # Обычная посылка, 5 кг, 20 км
print(calculate_delivery_cost(1, 100, fragile=True))  # Хрупкая посылка, 1 кг, 100 км
print(calculate_delivery_cost(1, 1)) # Обычная посылка, но попадает под минимальную стоимость


def analyze_numbers(numbers):

    if not numbers:
        return {"average": None, "min": None, "max": None, "even_count": None}

    total = 0
    even_count = 0

    for number in numbers:
        total += number
        if number % 2 == 0:
            even_count += 1

    average = total / len(numbers)
    min_number = min(numbers)
    max_number = max(numbers)

    return {"average": average, "min": min_number, "max": max_number, "even_count": even_count}

# Примеры использования
numbers1 = [1, 2, 3, 4, 5, 6]
result1 = analyze_numbers(numbers1)
print(f"Анализ списка {numbers1}: {result1}")

numbers2 = []
result2 = analyze_numbers(numbers2)
print(f"Анализ списка {numbers2}: {result2}")

numbers3 = [2, 4, 6, 8, 10]
result3 = analyze_numbers(numbers3)
print(f"Анализ списка {numbers3}: {result3}")

def filter_list(data, threshold):
    numbers = []
    for number in data:
        if number>= threshold:
            numbers.append(number)
    return (numbers)

data = [1, 5, 10, 2, 8, 12]
threshold = 7
result = filter_list(data, threshold)
print(result)  # Должно вывести: [10, 8, 12]


