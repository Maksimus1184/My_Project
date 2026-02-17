print("Привет, " + "мир!")
print("повтор" * 3)

n = 5 + 2
print(n)

n = 4
print(n+2)

number = 10
number += 5
print(number)

number -= 3
print(number)

number *= 4
print(number)

is_equal = 5 == 5      # True
is_not_equal = 5 != 2  # True
is_greater = 5 > 3     # True
is_less = 5 < 3        # False
print(is_equal)

result = None
print(result is None)     # True
print(result is not None) # False

number_one = 22
number_two = 58
result = number_one > 21 and number_two == 58
print(result)  # True

print("10 + 5 =", 10 + 5)

print("5 == 5:", 5 == 5)

print("True and False:", True and False)

print(True and True)
print(True and False)
print(False and True)
print(False and False)

'''Логическое ИЛИ (OR)'''
print(True or True)
print(True or False)
print(False or True)
print(False or False)

'''Логическое НЕ (NOT)'''
print(not True)
print(not False)

'''Комбинирование логических операций'''
# Комбинируем AND и OR
print((True or False) and (False or False))

number = 10
assert number < 0, f"Ожидается, что {number} будет меньше 0"