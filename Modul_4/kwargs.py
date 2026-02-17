import functools

def test_greet():
    def greet(**kwargs):
        if "name" in kwargs:
            print(f"Hello, {kwargs['name']}!")
        else:
            print("Hello, stranger!")

    greet(name="Alice")  # Вывод: Hello, Alice!
    greet()              # Вывод: Hello, stranger!

    def greet(**kwargs):
        if "name" and 'age' in kwargs:
            print(f"Привет, {kwargs['name']}! Тебе {kwargs['age']} лет")

    greet(name="Alice", age=25)

    def create_dict(**kwargs):
        for key, value in kwargs.items():
            print(f'{key}:{value}')
        return kwargs

    my_dictionary = create_dict(a=1, b=2, c=3)
    print(my_dictionary)

    def update_settings(default_settings, **kwargs):
        """
        Обновляет базовые настройки с помощью дополнительных аргументов.

        Args:
            default_settings (dict): Базовые настройки в виде словаря.
            **kwargs: Дополнительные настройки для обновления.

        Returns:
            dict: Обновленный словарь настроек.
        """
        updated_settings = default_settings.copy()  # Создаем копию, чтобы не изменять исходный словарь
        updated_settings.update(kwargs)  # Обновляем словарь с помощью kwargs
        return updated_settings

    default_settings = {"theme": "light", "notifications": True}
    print(update_settings(default_settings, theme="dark", volume=80))


    def filter_kwargs(**kwargs):
        """
        Принимает именованные аргументы и возвращает словарь, содержащий только те аргументы,
        у которых значения больше 10.

        Args:
            **kwargs: Именованные аргументы.

        Returns:
            dict: Словарь с отфильтрованными аргументами, у которых значения больше 10.
        """
        filtered_kwargs = {}
        for key, value in kwargs.items():
            if value > 10:
                filtered_kwargs[key] = value
        return filtered_kwargs

    # Пример вызова:
    print(filter_kwargs(a=5, b=20, c=15, d=3))

    def log_kwargs(func):
        """
        Декоратор, который выводит все именованные аргументы, переданные в декорируемую функцию.

        Args:
            func (callable): Функция, которую нужно декорировать.

        Returns:
            callable: Обертка вокруг оригинальной функции.
        """

        # Используем functools.wraps, чтобы сохранить метаданные оригинальной функции
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # Выводим все именованные аргументы (kwargs), переданные в обертку
            print(f"Called with kwargs: {kwargs}")

            # Вызываем оригинальную функцию с ее аргументами (позиционными и именованными)
            # и сохраняем ее результат.
            result = func(*args, **kwargs)

            # Возвращаем результат оригинальной функции, чтобы функция работала как ожидалось
            return result

        return wrapper

    # Пример использования согласно заданию:
    @log_kwargs
    def my_function(a, b,**extra_args):  #  **extra_args позволяет функции принимать дополнительные именованные аргументы
        """
        Пример функции, которая складывает два числа и может принимать
        дополнительные именованные аргументы, которые не используются в вычислениях.
        """
        return a + b

    # Вызываем my_function с позиционными аргументами и дополнительными именованными аргументами
    result1 = my_function(5, 10, debug=True, verbose=False)
    print(f"Результат my_function: {result1}\n")

    def add_numbers(*args):
        total = 0
        for num in args:
            total += num
        return total

    print(add_numbers(1, 2, 3))  # 6
    print(add_numbers(10, 20, 30, 40))  # 100

    def create_list(*args):
        """Создает список из аргументов, переданных в функцию."""
        result_list = []  # Используем другое имя переменной, чтобы не затенять имя функции
        for r in args:
            result_list.append(r)  # Используем append, чтобы добавить элементы по одному
        return result_list  # Возвращаем список

    # Вызываем функцию и печатаем результат
    my_list = create_list(1, "apple", True, 3.14)
    print(my_list)

    def pass_arguments(x, y, z):
        print(x)
        print(y)
        print(z)

    def print_args(*args):
        if len(args) == 3:
            pass_arguments(*args)  # Если ровно 3 аргумента, передаем их в pass_arguments
        else:
            for arg in args:  # Иначе печатаем каждый аргумент по отдельности
                print(arg)

    pass_arguments("Hello", 42, False)
    # Вывод:
    # Hello
    # 42
    # False


    def find_max(*args):
        if not args:
            return None  # Если аргументы не переданы, возвращаем None
        numbers = [arg for arg in args if isinstance(arg, (int, float))]
        if not numbers:
            return None  # Если чисел нет, возвращаем None
        return max(numbers)

    # Вызываем функцию и печатаем результат
    my_max_number = find_max(10, 20, 5, 100, 50)
    print(my_max_number)  # Выведет 100

    def join_strings(*args):
        return " ".join(args)

    print(join_strings("Hello", "world", "!"))  # Вывод: Hello world !

    def example_function(*args, **kwargs):
        print(f"Args: {args}")
        print(f"Kwargs: {kwargs}")

    example_function(1, 2, 3, name="Alice", age=25)
    # Вывод:
    # Args: (1, 2, 3)
    # Kwargs: {'name': 'Alice', 'age': 25}
