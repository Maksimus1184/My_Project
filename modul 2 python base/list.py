numbers = [1, 2, 3, 4, 5]
people = ["Tom", "Sam", "Bob"]
print(numbers)
print(people)

numbers1 = [1, 2, 3, 4, 5]
numbers2 = list(numbers1)
print(numbers2)

letters = list("Hello")
print(letters)

people = ["Tom", "Sam", "Bob"]
'''получение элементов с начала списка'''
print(people[0])
print(people[1])
print(people[2])

'''получение элементов с конца списка'''
print(people[-2])
print(people[-1])
print(people[-3])

people = ["Tom", "Sam", "Bob"]
people[1] = "Mike"
print(people[1])
print(people)

my_list = [1, 2, "крыша", False]
length = len(my_list)
print(length)

# append
fruits = ["яблоко", "банан", "вишня"]
fruits.append("апельсин")
print(fruits)

# insert
fruits = ['банан', 'яблоко']
fruits.insert(1, 'апельсин')
print(fruits)

# extend
fruits = ['банан', 'яблоко']
fruits.extend(['груша', 'апельсин', 'вишня'])
print(fruits)

# index
fruits = ['банан', 'яблоко', 'апельсин']
index = fruits.index('апельсин')
print(index)

# remove
fruits = ['банан', 'яблоко', 'апельсин']
fruits.remove('банан')
print(fruits)

# clear
fruits = ['банан', 'яблоко', 'апельсин']
fruits.clear()
print(fruits)

# pop
fruits = ['банан', 'яблоко', 'апельсин']
pop = fruits.pop(0)
print(fruits)  # ['яблоко', 'апельсин']
print(pop)

fruits1 = ["яблоко", "банан"]
fruits2 = ["апельсин", "ананас"]
fruits3 = fruits1 + fruits2
print(fruits3)

fruits = [
    ["яблоко", "розовые"],
    ["апельсин", "цитрусовые"],
    ["ананас", "бромелиевые"]
]

print(fruits[0])
print(fruits[0][0])
print(fruits[0][1])

fruits = [
    ["яблоко", "розовые"],
    ["апельсин", "цитрусовые"],
    ["ананас", "бромелиевые"]
]

# создание вложенного списка
new_fruit = list()
new_fruit.append("банан")
new_fruit.append("банановые")
# добавление вложенного списка
fruits.append(new_fruit)

print(fruits[-1])  # ["банан", "банановые"]

# добавление во вложенный список
fruits[-1].append("желтый")

print(fruits[-1])  # ["банан", "банановые", "желтый"]

# удаление последнего элемента из вложенного списка
fruits[-1].pop()
print(fruits[-1])  # ["банан", "банановые"]

# удаление всего последнего вложенного списка
fruits.pop(-1)

a = [1, 2, 3]
b = [4, 5, 6]
c = a + b
assert len(c) == len(a) + len(b), "Длина списка c не равна сумме длин списков a и b"
print(c)

numbers = [10, 20, 40, 50]
numbers.insert(2,"30")
print(numbers)
numbers.clear()
print(numbers)

new_list = [[1, 2, 3], ["a", "b", "c"], [True, False]]
element_b = new_list[1][1]
assert element_b == "b", "Извлеченный элемент не равен 'b'"
print(element_b)
last_item = new_list[0].pop()
assert last_item == 3, "last_item не равен 3"
print(new_list)
print(last_item)