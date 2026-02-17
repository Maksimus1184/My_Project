my_tuple = (1, 2, 3)
print(my_tuple)

my_tuple = 1, 2, 3
print(my_tuple)

my_tuple = (1,)
print(type(my_tuple))

empty_tuple = ()
print(empty_tuple)

fruits = ["яблоко", "банан", "вишня"]
fruits_tuple = tuple(fruits)
print(fruits_tuple)

my_tuple = (10, 20, 30)
print(my_tuple[0])  # 10
print(my_tuple[1])  # 20

print(my_tuple[-1])  # 30
print(my_tuple[-2])  # 20

tuple1 = ({"object": "in_tuple"}, 2)
tuple2 = tuple(tuple1)
assert tuple1 == tuple2, f'кортеж {tuple1} не равен {tuple2}'
print(tuple1 == tuple2)

my_tuple = (1, 2, 3)
print(len(my_tuple))

coordinates = (10, 20)
x, y = coordinates
print(x)
print(y)

values = (1, 2, 3, 4, 5)

a, b, *rest = values
print(a)
print(b)
print(rest)

x = 10
y = 20
coordinates = (x, y)
print(coordinates)

tuple1 = ({"object": "in_tuple"}, 2)
tuple2 = (3, ["стринга", 1, True])
combined = tuple1 + tuple2
print(combined)
print(combined[0]['object'])

my_tuple = (10, 20, 30)
print(my_tuple.index(20))

my_tuple = ("apple", "banana", "cherry", "apple")
print(my_tuple.index("apple"))
apple_count = my_tuple.count("apple")
print(apple_count)
a, b, *rest = my_tuple
print(a)
print(b)
print(rest)
a = "apple"
b = "banana"
tuple_2 = (a, b, "cherry", "apple")
print(tuple_2)
assert len(tuple_2) == 2, "Длина tuple_2 не равна 2"
print("Тест пройден: длина tuple_2 равна 2")

