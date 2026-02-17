x = 25
y = 4
print(x + y)   # (сложение)
print(x - y)   # (вычитание)
print(x * y)   # (умножение)
print(x // y)  # (целочисленное деление)
print(x / y)  #  (нецелочисленное деление)
print(x % y)  # (остаток от деления)

num = 15
num += 10  # num = num + 10
num -= 5   # num = num - 5
print(num)

float_num = 12.99
int_num = int(float_num)
print(int_num)

string_num = "45"
converted_num = int(string_num)
print(string_num)

invalid_string = "hello123"
resault = invalid_string [5:9]
print(resault)

num1 = -56
abs_num1 = abs(num1)
print(abs_num1)

num2 = -4.8
abs_num2 = abs(num2)
print(abs_num2)

base = 5
exponent = 3
result = pow(base,exponent)
print(result)

number = 10
power_result = pow(number,4)
print(power_result)

a = 2
b = 8
print(pow(a,b))

num1 = 10
num2 = 20
num3 = 5
max_value = max(num1,num2,num3)
print(max_value)

a = 15
b = 23
c = 42
d = 7
min_value = min(a,b,c,d)
print(min_value)

numbers = [3, 8, 1, 25, 19, 4, 7]
max1 = max(numbers)
min1 = min(numbers)
print(max1,min1)

x = 25
y = 4
quotient = x//y
remainder = x%y
print(quotient)
print(remainder)

total_seconds = 7853
minutes =total_seconds//60
seconds = total_seconds%60
print(minutes)
print(seconds)

a = 47
b = 5
div_count = a//b
leftover = a%b
print(div_count)
print(leftover)

num1 = 789
num_length = len(str(num1))
print(num_length)

large_number = 1234567890123
print(len(str(large_number)))

phone_number = 84951234567
print(len(str(phone_number)))
