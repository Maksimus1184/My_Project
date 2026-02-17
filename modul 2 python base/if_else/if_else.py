number = 5

if number > 0:
    print("Число положительное")

print("продолжаю работу")

number = 5

number = -5
if number > 0:
    print("Число положительное")

print("продолжаю работу")

number = 5
if True:
    print("Число положительное")

print("продолжаю работу")

number = 5
if False:
    print("Число положительное")

print("продолжаю работу")

numbers = [1, 2, 3, 4, 5]
if 10 in numbers:
    index_of_10 = numbers.index(10)
    print(index_of_10)

number = -3

if number > 0:
    print("Число положительное")
else:
    print("Число отрицательное или ноль")

number = 35

if number % 2 == 0:
    print(f"Число {number} четное")
else:
    print(f"Число {number} нечетное")

number = 0

if number > 0:
    print("Число положительное")
elif number < 0:
    print("Число отрицательное")
else:
    print("Число равно нулю")

temperature = 120

if temperature < 0:
    print("Вода замёрзла (лёд)")
elif 0 <= temperature < 100:
    print("Вода жидкая")
elif temperature == 100:
    print("Вода закипела")
else:
    print("Вода в состоянии пара")

number = 10

if number > 0:
    if number % 2 == 0:
        print("Число положительное и чётное")
    else:
        print("Число положительное и нечётное")
else:
    print("Число отрицательное или равно нулю")

number = 256

if number == 0:
    print("Число равно нулю")
elif number % 2 == 0 and number > 0:
    print("Чётное и положительное")
elif number % 2 == 0 and number < 0:
    print("Чётное и отрицательное")
elif number % 2 != 0 and number > 0:
    print("Нечётное и положительное")
else:
    print("Нечётное и отрицательное")

if 10 > 5:
    pass  # Ничего не делаем
else:
    print("Сработал else!") #блок else никогда не будет выполнен из-за всегда истинного условия в if

number = 5
if number > 20:
    pass
else:
    print("Сработал else!")

number = -5
result = "Положительное" if number > 0 else "Неположительное"
print(result)

number1 = 10
number2 = 10  # Замените эти значения для проверки

if number1 > number2:
    print(f"Число {number1} наибольшее")
elif number2 > number1:
    print(f"Число {number2} наибольшее")
else:
    print("Числа равны")

number_1 = 15
number_2 = 32
result = f"{number_1} больше {number_2}" if number_1>number_1 else f"{number_2} больше {number_1} или {number_2} равно {number_1}"
print(result)

used_logins = ["user123", "hacker", "test_bot"]
new_login = used_logins [0]
print(new_login)
if new_login in used_logins:
    print("Этот логин уже использовался")
new_login_1 = "user125"
if new_login_1 in used_logins:
    print("Этот логин уже использовался")
else:
    print("Этот логин еще не использовался")
