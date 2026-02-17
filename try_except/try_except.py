try:
    value = int(input("Введите число: "))  # Попытка преобразовать ввод пользователя в число
    result = 10 / value
except ValueError:  # Если введено не число
    print("Ошибка: нужно вводить только числа!")
except ZeroDivisionError:  # Деление на ноль
    print("Ошибка: деление на ноль!")
except Exception as e:  # Общее исключение для любых других ошибок
    print("Произошла ошибка:", e)
else:  # Блок выполнится, если исключений не было
    print(f"Результат: {result}")
finally:  # Этот блок выполнится в любом случае
    print("Завершение программы.")

def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("На ноль делить нельзя!")  # Генерируем исключение
    return a / b

try:
    print(divide(10, 0))
except ZeroDivisionError as e:
    print("Ошибка:", e)


def safe_divide(a, b):
    a = int(input("Введите первое число: "))  # Попытка преобразовать ввод пользователя в число
    b = int(input("Введите второе число: "))  # Попытка преобразовать ввод пользователя в число
    try:
        result = a / b
    except ValueError:  # Если введено не число
        print("Ошибка: нужно вводить только числа!")
    except ZeroDivisionError:  # Деление на ноль
        print("Ошибка: деление на ноль!")
    except Exception as e:  # Общее исключение для любых других ошибок
        print("Произошла ошибка:", e)
    else:  # Блок выполнится, если исключений не было
        print(f"Результат: {result}")
    finally:  # Этот блок выполнится в любом случае
        print("Завершение программы.")

safe_divide(10, 2)


def read_file(filename):
    if not filename:
        print("Ошибка: Имя файла не может быть пустым.")
        return  # Важно выйти из функции, чтобы не продолжать выполнение

    try:
        with open(filename, 'r') as file:
            content = file.read()
        print("Содержимое файла:")
        print(content)

    except FileNotFoundError:
        print(f"Ошибка: Файл '{filename}' не найден.")
    except Exception as e:
        print(f"Произошла ошибка при чтении файла: {e}")
    finally:
        print("Завершение программы.")


# Пример использования:
read_file("my_file.txt")  # Замените "my_file.txt" на имя существующего или несуществующего файла
read_file("")  # Пример с пустым именем файла


def divide_numbers(numbers):

    for num in numbers:
        try:
            result = 100 / num  # Делим 100 на число из списка
            print(f"100 / {num} = {result}")
        except ZeroDivisionError:
            print(f"Ошибка: Деление на ноль! Число {num} пропущено.")
        except TypeError:
            print(f"Ошибка: Некорректный тип данных! Число {num} пропущено.")
        except Exception as e:
            print(f"Произошла ошибка при делении на {num}: {e}")

# Примеры использования
numbers1 = [10, 20, 0, 50]
divide_numbers(numbers1)

numbers2 = [5, "abc", 10, 0, 20]
divide_numbers(numbers2)



