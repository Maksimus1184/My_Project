my_set = {1, 2, 3}
print(my_set)

empty_set = set()
print(empty_set)

fruits = ["яблоко", "банан", "вишня"]
fruits_set = set(fruits)
print(fruits_set )

fruits = ["яблоко", "банан", "вишня", "яблоко"]
fruits_set = set(fruits)
fruits_set2 = fruits_set.copy()
print(fruits_set2)

fruits = ["яблоко", "банан", "вишня", "яблоко"]
fruits_set = set(fruits)
print(fruits_set)

my_set = {1, 2, 3, 4}
element = my_set.pop()
print(element)  # Случайный элемент
print(my_set)

my_set = {1, 2, 3}
my_set.add(4)
print(my_set)  # Вывод: {1, 2, 3, 4}

# Попытка добавить дубликат
my_set.add(2)
print(my_set)  # Вывод: {1, 2, 3, 4} (без изменений)

my_set = {1, 2, 3}

# Удаление с remove()
my_set.remove(2)
print(my_set)  # Вывод: {1, 3}

# Удаление с discard()
my_set.discard(4)  # Ошибки нет, хотя 4 не в множестве

# Удаление случайного элемента с pop()
removed = my_set.pop()
print(removed)  # Вывод: 1 или 3 (случайно)
print(my_set)   # Оставшиеся элементы

# Очистка множества
my_set.clear()
print(my_set)  # Вывод: set()

my_set = {1, 2, 3}
print(len(my_set))

set1 = {1, 2, 3}
set2 = {3, 4, 5}
union_set = set1 | set2
print(union_set)

set1 = {1, 2, 3}
set2 = {3, 4, 5}
union_sets = set1.union(set2)
print(union_sets)

set1 = {1, 2, 3}
set2 = {3, 4, 5}

intersection_set = set1 & set2  # пример с оператором
intersection_set2 = set1.intersection(set2)  # пример с методом
print(intersection_set)
print(intersection_set2)

set1 = {1, 2, 3}
set2 = {3, 4, 5}

difference_set = set1 - set2  # пример через оператор
difference_set_1 = set1.difference(set2)  # Пример через метод
print(difference_set)  # Вывод: {1, 2}
print(difference_set_1)  # Вывод: {1, 2}

set1 = {1, 2, 3}
set2 = {3, 4, 5}

symmetric_diff = set1 ^ set2  # Пример через оператор
symmetric_diff_1 = set1.symmetric_difference(set2)  # Пример через метод
print(symmetric_diff)  # Вывод: {1, 2, 4, 5}
print(symmetric_diff_1)  # Вывод: {1, 2, 4, 5}

set1 = {1, 2}
set2 = {1, 2, 3}

# Проверка подмножества
print(set1 < set2)   # True: set1 строго подмножество set2
print(set1 <= set2)  # True: set1 подмножество set2

# Проверка надмножества
print(set2 > set1)   # True: set2 строго надмножество set1
print(set2 >= set1)  # True: set2 надмножество set1

set1 = {1, 2, 3}
set2 = {3, 2, 1}

print(set1 == set2)  # True: элементы одинаковые
print(set1 <= set2)  # True: set1 подмножество set2
print(set1 >= set2)  # True: set1 надмножество set2
print(set1 < set2)   # False: set1 не строго подмножество set2

set1 = {1, 2, 3}
set2 = {3, 4, 5}

print(set1 < set2)   # False: set1 не подмножество set2
print(set1 > set2)   # False: set1 не надмножество set2
print(set1 == set2)  # False: множества не равны

set1 = {1, 2}
set2 = {1, 2, 3}

# Проверка подмножества
print(set1.issubset(set2))  # True
print(set2.issubset(set1))  # False

# Проверка надмножества
print(set2.issuperset(set1))  # True
print(set1.issuperset(set2))  # False

list1 = [10, 20, 30, 40, 50]
list2 =  [20, 25, 30, 35, 40]
set1 = set(list1)
set2 = set(list2)
difference_set_1 = set1.difference(set2)
symmetric_diff_set_1 = set1.symmetric_difference(set2)
intersection_set = set1.intersection(set2)
print(difference_set_1)
print(symmetric_diff_set_1)
print(intersection_set)