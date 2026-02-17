# список
colors = ["red", "green", "blue"]
print(id(colors))
colors.append("yellow")
print(colors)
colors.remove("green")
print(colors)
print(id(colors))

# множество
numbers = {1, 2, 3}
print(id(numbers))
numbers.add(4)
print(numbers)
print(id(numbers))

# словарь
person = {"name": "Max", "age": 41}
person["job"] = "developer"
print(person)

# Сравнение с неизменяемыми типами (список и кортеж)
colors = ["red", "green", "blue"]
my_tuple = ("red", "green", "blue")
colors.append("blue")
print(colors)
my_tuple[0] = "blue"
print(my_tuple)