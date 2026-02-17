import math

x = 10.5
y = 3.2
print (x+y)
print (x-y)
print(x*y)
print(x/y)
print(x**y)

price = 19.99
quantity = 3
total = price * quantity
print (total)

radius = 7.5
area = 3.14159 * radius ** 2
print(area)

weight_kg = 75.8
weight_lb = weight_kg / 2.20462
print(weight_lb)

value = 3.14159
rounded_value = round(value,2)
print(rounded_value)

price = 19.999
rounded_price = round(price)
print(rounded_price)

grades = [89.9, 92.75, 88.6, 91.3]
rounded_grades = []

for grade in grades:
  rounded_grade = round(grade, 1)
  rounded_grades.append(rounded_grade)
print(rounded_grades)

price = 19.99
rounded_down = math.floor(price)
rounded_up = math.ceil(price)
print(rounded_down,rounded_up)

height = 175.45
height_floor = math.floor(height)
height_ceil  = math.ceil(height)
print(height_ceil,height_floor)

score = 88.8
score_floor = math.floor(score)
score_ceil = math.ceil(score)
print(score_ceil, score_floor)

a = 1.0000001
b = 1.0000002
result = math.isclose(a, b,  rel_tol=1e-07)
print(result)

price1 = 19.999
price2 = 20.0
result1 = math.isclose(price1, price2,  rel_tol=1e-5)
result2 = math.isclose(price1, price2,  rel_tol=1e-3)
print(result1,result2)

distance1 = 150.002
distance2 = 150.003
result = math.isclose(distance1, distance2,  abs_tol=0.001)
print(result)

number1 = 10.0
number2 = 10.5
is_whole_number1 = number1.is_integer()
is_whole_number2 = number2.is_integer()
print(is_whole_number1)
print(is_whole_number2)



num = 259
if num.is_integer():
    print("Число целое")
else:
    print("Число не является целым")

large_value = 3.6e5
small_value = 4.2e-3
print(large_value)
print(small_value)




