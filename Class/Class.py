class Human:
    # конструктор
    def __init__(self):
        print("Создание объекта Human")


human1 = Human()  # Создание объекта Human
human2 = Human()  # Создание объекта Human

class Human:
    def __init__(self, name, age, gender):
        self.name = name  # Атрибут name для объекта
        self.age = age  # Атрибут age для объекта
        self.gender = gender  # Атрибут gender  для объекта

# Создаем объект класса Human
human1 = Human("Вася", 30, "женский")
human2 = Human("Геннадий", 25, "мужской")

print(human1.name)  # Вывод: Вася
print(human2.age)   # Вывод: 25

class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

# Создаем объект класса Book
book1 = Book("Война и Мир", "Лев Толстой", "2000")
book2 = Book("Вий", "Николай Гоголь", "1200")

print(f"Название: {book1.title}, Автор: {book1.author}, Страниц: {book1.pages}")
print(f"Название: {book2.title}, Автор: {book2.author}, Страниц: {book2.pages}")

class Book:
    pass
book1 = Book()
book1.title = "Ревизор"
print(book1.title)


class Employee:
    company_name = "TechCorp"  # Атрибут класса

    def __init__(self, name, position):
        self.name = name  # Атрибут объекта
        self.position = position  # Атрибут объекта

    def display_info(self):
        print(f"{self.name} works as a {self.position} at {Employee.company_name}.")


# Создание объектов класса Employee
emp1 = Employee("Alice", "Developer")
emp2 = Employee("Bob", "Designer")

emp1.display_info()  # Вывод: Alice works as a Developer at TechCorp.
emp2.display_info()  # Вывод: Bob works as a Designer at TechCorp.

# Изменение атрибута класса
Employee.company_name = "DevSolutions"
emp1.display_info()  # Вывод: Alice works as a Developer at DevSolutions.

class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def __repr__(self):
        return f"Book(title='{self.title}', author='{self.author}', pages={self.pages})"

# Создаем объекты класса Book
book1 = Book("Война и Мир", "Лев Толстой", "2000")
book2 = Book("Вий", "Николай Гоголь", "1200")

print(book1)
print(book2)


class Person:
    name = "Undefined"

    def print_name(self):
        print(self.name)


tom = Person()
tom.print_name()  # Undefined

tom.name = "Tom"
tom.print_name()  # Tom

class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def speak(self):
        print(f"I am an animal, my name is {self.name} and my age is {self.age}")

# Создаем объект класса Animal
animal1 = Animal("София", "5")

# Вызываем метод speak() до изменения атрибутов
print("До изменения атрибутов:")
animal1.speak()

# Изменяем атрибуты name и age
animal1.name = "Феликс"
animal1.age = "1"

# Вызываем метод speak() после изменения атрибутов
print("\nПосле изменения атрибутов:")
animal1.speak()

class Numbers:
    def __init__(self, number1, number2):
        self.number1 = number1
        self.number2 = number2

    def max_number(self):
        if self.number1 > self.number2:
            print(f"Число {self.number1} больше числа {self.number2}")
        elif self.number2 > self.number1:
            print(f"Число {self.number2} больше числа {self.number1}")
        else:
            print(f"Числа {self.number1} и {self.number2} равны")

    def even_number(self):
        if self.number1 % 2 == 0:
            print(f"Число {self.number1} четное")
        else:
            print(f"Число {self.number1} нечетное")

        if self.number2 % 2 == 0:
            print(f"Число {self.number2} четное")
        else:
            print(f"Число {self.number2} нечетное")

    def negative_number(self):
        if self.number1 < 0:
            print(f"Число {self.number1} отрицательное")
        elif self.number1 > 0:
            print(f"Число {self.number1} положительное")
        else:
            print(f"Число {self.number1} равно нулю")

        if self.number2 < 0:
            print(f"Число {self.number2} отрицательное")
        elif self.number2 > 0:
            print(f"Число {self.number2} положительное")
        else:
            print(f"Число {self.number2} равно нулю")

# Получаем числа от пользователя
number1 = int(input("Введите первое число: "))
number2 = int(input("Введите второе число: "))

# Создаем объект класса Numbers
numbers = Numbers(number1, number2)

# Вызываем метод max_number
numbers.max_number()
numbers.even_number()
numbers.negative_number()

class Animal:
    def speak(self):
        print("I am an animal")

# Dog наследует свойства и методы Animal
class Dog(Animal):
    def bark(self):
        print("Woof! Woof!")

# Используем
dog = Dog()
dog.speak()  # Вывод: I am an animal
dog.bark()   # Вывод: Woof! Woof!

class Bird:
    def speak(self):
        print("Chirp chirp")

class Parrot(Bird):
    def speak(self):
        print("I can mimic human speech!")

bird = Bird()
parrot = Parrot()

bird.speak()   # Вывод: Chirp chirp
parrot.speak() # Вывод: I can mimic human speech!

class Animal:
    def __init__(self, name):
        print("Animal init called")
        self.name = name

class Dog(Animal):
    def __init__(self, name, breed):
        print("Dog init called")
        super().__init__(name)  # Вызов __init__ родителя
        self.breed = breed

dog = Dog("Rex", "Bulldog")
print(dog.name)  # Rex
print(dog.breed)  # Bulldog
"""
class Account:
    def __init__(self, name_user, balance):
        self.name_user = name_user
        try:
            self.balance = int(balance)
            if self.balance < 0:
                print("Ошибка: Начальный баланс не может быть отрицательным.")
                self.balance = 0
        except ValueError:
            print("Ошибка: Некорректный ввод для баланса.")
            self.balance = 0

    def deposit(self, amount):
        try:
            amount = int(amount)
            if amount > 0:
                self.balance += amount
                print(f"Депозит {amount} успешно внесен. Новый баланс {self.name_user}: {self.balance}")
            else:
                print("Сумма депозита должна быть положительной.")
        except ValueError:
            print("Ошибка: Некорректный ввод для суммы депозита.")

    def withdraw(self, amount):
        try:
            amount = int(amount)
            if amount > 0:
                if self.balance >= amount:
                    self.balance -= amount
                    print(f"Снятие {amount} успешно выполнено. Новый баланс {self.name_user}: {self.balance}")
                else:
                    print("Недостаточно средств на счете.") # Правильное сообщение
            else:
                print("Сумма снятия должна быть положительной.")
        except ValueError:
            print("Ошибка: Некорректный ввод для суммы снятия.")


class SavingsAccount(Account):
    def __init__(self, name_user, balance, interest_rate): # правильный вызов родительского конструктора
        super().__init__(name_user, balance)  # Вызов __init__ родителя с name_user и balance
        self.interest_rate = interest_rate

    def withdraw(self, amount):
        try:
            amount = int(amount)
            if amount > 0:
                if self.balance - amount >= 100: # проверяем, что после снятия останется не меньше 100
                    self.balance -= amount
                    print(f"Снятие {amount} успешно выполнено. Новый баланс {self.name_user}: {self.balance}")
                else:
                    print("Снятие невозможно. Минимальный остаток на счете должен быть не менее 100 рублей.") # Правильное сообщение
            else:
                print("Сумма снятия должна быть положительной.")
        except ValueError:
            print("Ошибка: Некорректный ввод для суммы снятия.")


# Пример использования Account
name = input("Введите имя пользователя для обычного счета: ")
balance = input("Введите первоначальный баланс для обычного счета: ")
account1 = Account(name, balance)

deposit_amount = input("Введите сумму для депозита на обычный счет: ")
account1.deposit(deposit_amount)

withdraw_amount = input("Введите сумму для снятия с обычного счета: ")
account1.withdraw(withdraw_amount)

# Пример использования SavingsAccount
name = input("Введите имя пользователя для сберегательного счета: ")
balance = input("Введите первоначальный баланс для сберегательного счета: ")
interest_rate = input("Введите процентную ставку для сберегательного счета: ")
savingsaccount1 = SavingsAccount(name, balance, interest_rate)

deposit_amount = input("Введите сумму для депозита на сберегательный счет: ")
savingsaccount1.deposit(deposit_amount)

withdraw_amount = input("Введите сумму для снятия со сберегательного счета: ")
savingsaccount1.withdraw(withdraw_amount)
"""
class Dog:
    species = "Canis familiaris"  # Атрибут класса

    @classmethod
    def get_species(cls):  # cls ссылается на класс Dog
        return cls.species

print(Dog.get_species())

class Cat:
    count = 0

    def __init__(self, name):
        self.name = name
        Cat.count += 1  # Увеличиваем счетчик при создании объекта

    @classmethod
    def get_count(cls):
        return cls.count

cat1 = Cat("Barsik")
cat2 = Cat("Murzik")
cat3 = Cat("Pushok")

print(Cat.get_count())      # Вывод: 3
print(cat1.get_count())    #Вывод: 3

class Animal:
    species = []  # Атрибут класса: список всех зарегистрированных видов

    def __init__(self, species_name):
        self.species_name = species_name
        self.add_species(species_name)  # Добавляем вид при создании объекта

    @classmethod
    def add_species(cls, species_name):
        """Добавляет новый вид в реестр, если его там еще нет."""
        if species_name not in cls.species:
            cls.species.append(species_name)

    @classmethod
    def show_species(cls):
        """Выводит список всех зарегистрированных видов."""
        print("Зарегистрированные виды животных:")
        for species in cls.species:
            print(f"- {species}")


# Пример использования:
animal1 = Animal("Собака")
animal2 = Animal("Кошка")
animal3 = Animal("Собака")  # Не добавится, т.к. уже есть "Собака"

Animal.show_species()

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def create_anonymous(cls): #метод класса
      return cls("Anonymous", 0)

    def introduce(self):
        print(f"My name is {self.name} and I am {self.age} years old.")

# Обычное создание объекта
person1 = Person("Alice", 30)
person1.introduce()

# Создание объекта через метод класса
person2 = Person.create_anonymous()
person2.introduce()
print(type(person1))
print(type(person2))

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def from_birth_year(cls, name, birth_year):
        current_year = 2024
        age = current_year - birth_year
        return cls(name, age)  # Создаем объект Person!

person1 = Person("Ivan", 30)                 #обычный способ создания объекта
person2 = Person.from_birth_year("Petr", 1995)  # Используем метод класса


class MathUtils:
    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def multiply(a, b):
        return a * b

    @staticmethod
    def is_positive(x):
        return x > 0


# Использование статических методов
print(MathUtils.add(5, 7))  # Вывод: 12
print(MathUtils.multiply(3, 4))  # Вывод: 12

class CurrencyConverter:
    @staticmethod
    def usd_to_eur(amount):
        usd = amount * 0.85
        return usd

    @staticmethod
    def eur_to_usd(amount):
        eur = amount* 1.18
        return eur

# Использование статических методов
print(CurrencyConverter.usd_to_eur(5))
print(CurrencyConverter.eur_to_usd(3))

class BankAccount:
    def __init__(self, balance):
        self._balance = balance  # Защищенный атрибут

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
        else:
            print("Сумма депозита должна быть положительной.")

    def withdraw(self, amount):
        if 0 < amount <= self._balance :
            self._balance -= amount
        else:
            print("Недостаточно средств или некорректная сумма.")

    def get_balance(self):
        return self._balance

account = BankAccount(1000)
account.deposit(500)
account.withdraw(2000)
print(account.get_balance())
"""Мы можем обратиться к защищенному атрибуту напрямую, но это не рекомендуется"""
print(account._balance)  # Вывод: 1500 (но лучше использовать account.get_balance())

account._balance = -1000 #можем изменить напрямую, но это плохо
print(account.get_balance()) #вывод -1000, что недопустимо
account.withdraw(100)
print(account.get_balance()) #вывод -1100, что недопустимо

class Parent:
    def __init__(self):
        self.attribute = "Parent attribute"

class Child(Parent):
    def __init__(self):
        super().__init__()  # Вызываем конструктор родительского класса
        self.attribute = "Child attribute"

parent = Parent()
child = Child()

print(parent.attribute)  # Вывод: Parent attribute
print(child.attribute)   # Вывод: Child attribute

class Parent:
    def __init__(self):
        self.__attribute = "Parent attribute"

    def get_parent_attribute(self):  # Вот здесь еще метод для обращения к атрибуту
        return self.__attribute

class Child(Parent):
    def __init__(self):
        super().__init__()
        self.__attribute = "Child attribute"

    def get_child_attribute(self):  # И тут еще метод для обращения к атрибуту
        return self.__attribute

parent = Parent()
child = Child()

print(parent.get_parent_attribute())  # Вывод: Parent attribute
print(child.get_parent_attribute()) # Вывод: Parent attribute (благодаря искажению имен)
print(child.get_child_attribute())  # Вывод: Child attribute

# Прямой доступ к "приватным" атрибутам (используя искаженное имя):
print(parent._Parent__attribute) #вывод Parent attribute
print(child._Parent__attribute) #вывод Parent attribute
print(child._Child__attribute) #вывод Child attribute

class Person:
    def __init__(self, name, age):
        self._name = name  # _ показывает, что атрибут "внутренний"
        self._age = age

    def get_name(self):
        return self._name

    def set_name(self, new_name):
        self._name = new_name

    def get_age(self):
        return self._age

    def set_age(self, new_age):
        if new_age < 0:  # Проверка значения (возраст не может быть отрицательным)
            print("Возраст должен быть неотрицательным!")
        else:
            self._age = new_age

"""Создаем объект класса Person"""
person = Person("Иван", 25)

"""Используем сеттеры для установки значений (с частичной проверкой)"""
person.set_age(-10)  # Вывод: Возраст должен быть неотрицательным!

"""Используем геттер для получения значения"""
print(person.get_name())  # Вывод: Иван

person.set_name("Алексей")
print(person.get_name()) #вывод Алексей
person.set_age(30)
print(person.get_age()) #вывод 30

class Person:
    def __init__(self, name, age):
        self._name = name
        self._age = age

    @property  # Декоратор для геттера name
    def name(self):
        return self._name

    @name.setter  # Декоратор для сеттера name
    def name(self, new_name):
        self._name = new_name

    @property  # Декоратор для геттера age
    def age(self):
        return self._age

    @age.setter  # Декоратор для сеттера age
    def age(self, new_age):
        if new_age < 0: # Проверка значения (возраст не может быть отрицательным)
            print("Возраст должен быть неотрицательным!")
        else:
            self._age = new_age

# Создаем объект
person = Person("Петр", 30)

"""Обращаемся к атрибутам как к обычным переменным"""
person.age = -5  # Вывод: Возраст должен быть неотрицательным!

"""Теперь передадим положительное значение"""
person.age = 35
print(person.age) #вывод 35

class Book:
    def __init__(self, title, author, pages):
        self._title = title
        self._author = author
        self._pages = pages

    @property  # Декоратор для геттера title
    def title(self):
        return self._title

    @title.setter  # Декоратор для сеттера title
    def title(self, new_title):
        self._title = new_title

    @property  # Декоратор для геттера author
    def author(self):
        return self._author

    @author.setter  # Декоратор для сеттера author
    def author(self, new_author):
        self._author = new_author

    @property  # Декоратор для геттера pages
    def pages(self):
        return self._pages

    @pages.setter  # Декоратор для сеттера pages
    def pages(self, new_pages):
        if new_pages < 0:  # Проверка значения
            print("Количество страниц должно быть неотрицательным!")
        else:
            self._pages = new_pages


# Создаем объект Book вне класса
book = Book("Мастер и Маргарита", "Михаил Булгаков", 384)
print(book.title)  # Вывод: Мастер и Маргарита
book.pages = -10  # Вывод: Количество страниц должно быть неотрицательным.
print(book.pages)  # Вывод: 384
book.pages = 400
print(book.pages)  # Вывод: 400


class BankAccount:
    def __init__(self, account_number, balance):
        self._account_number = account_number
        self._balance = balance

    @property  # Декоратор для геттера balance
    def balance(self):
        return self._balance

    @balance.setter  # Декоратор для сеттера balance
    def balance(self, new_balance):
        self._balance = new_balance # Сеттер balance() теперь просто устанавливает новое значение

    def withdraw(self, amount):
        if 0 < amount <= self._balance:
            self._balance -= amount
            print(f"Снято {amount} со счета {self._account_number}.  Остаток: {self._balance}")
        else:
            print(f"Недостаточно средств на счете {self._account_number} или некорректная сумма.")

    def get_balance(self):
        return self._balance

my_account = BankAccount(234512565894, 5000000)
print(f"Баланс счета {my_account._account_number} составляет {my_account.get_balance()}")
my_account.withdraw(5000000000)


from abc import ABC, abstractmethod

# Абстрактный класс
class Shape(ABC):
    @abstractmethod
    def draw(self):
        pass

    @abstractmethod
    def area(self):
        pass


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def draw(self):
        return "Рисуем круг"

    def area(self):
        return 3.14 * self.radius ** 2

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def draw(self):
        return "Рисуем прямоугольник"

    def area(self):
        return self.width * self.height

shapes = [Circle(5), Rectangle(4, 6)]

for shape in shapes:
    print(shape.draw())
    print("Площадь:", shape.area())


class Student:
    def __init__(self):
        print("Создается объект!")
        print(f"ID этого объекта: {id(self)}")

student1 = Student()
student2 = Student()

print(f"ID student1 снаружи: {id(student1)}")
print(f"ID student2 снаружи: {id(student2)}")