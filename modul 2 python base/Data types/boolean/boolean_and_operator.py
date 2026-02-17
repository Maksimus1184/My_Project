is_sunny = True
is_warm = True
can_go_to_beach = is_sunny and is_warm
print(can_go_to_beach)

has_ticket = True
has_passport = False
can_board_plane = has_ticket and has_passport
print(can_board_plane)

is_adult = True
has_permission = False
can_access_content = is_adult and has_permission
print (can_access_content)

one = 1
two = 2
realy = one>10 and two>10
print(realy)


is_weekend = True
is_holiday = False
can_sleep_in = is_weekend or is_holiday
print(can_sleep_in)

is_raining = True
has_umbrella = False
can_go_outside = not is_raining or has_umbrella
print(can_go_outside)

is_hungry = True
has_snack = False
can_eat_now = is_hungry or has_snack
print(can_eat_now)

is_hungry = False
has_snack = True
can_eat_now = is_hungry or has_snack
print(can_eat_now)

int_1 = 25
int_2 = 35
result = int_1 > 50 or int_2 < 30
print (result)

is_open = True
is_closed = not is_open
print(is_closed)

is_logged_in = False
needs_login = not is_logged_in
print (needs_login)

is_empty = True
has_items = not is_empty
print(has_items)

a = 5
b = 5
print(a == b)

age1 = 18
age2 = 25
assert age1 != age2
print(age1==age2)

password1 = "Maks2"
password2 = "Maks234"
assert password2 != password1
print(password2==password1)

age1 = 1
age2 = True
print(age1==age2)

a = 5
b = 10
print(a != b)

number1 = 45
number2 = 123
assert number1 != number2, "Числа не равны"
print("Числа не равны")

number1 = 10
print (number1 != False)

x = 10
y = 20
print(x < y)
print(x >= y)

a = 15
b = 10
print(a > b)
print(a < b)

age_person1 = 45
age_person2 = 25
print(age_person1>age_person2)

height1 = 172
height2 = 180
print(height1<height2)

temperature = 20
freezing_point = 0
print(temperature>=freezing_point)

number1 = 50
print(number1>=True)


