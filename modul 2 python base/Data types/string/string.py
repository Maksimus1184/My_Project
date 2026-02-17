MyName = "Maksim"
MyDogName = "Sofya"
MyAge = 41
Me = f"Name:{MyName} age:{MyAge}"
print(Me)

I_and_my_dog = MyName + "," + MyDogName + "!"
print(I_and_my_dog)

city = "Москва"
sub_string = city[0:3]
print(sub_string)

city = "Москва"
sub_string = city[::2]
print(sub_string)

text = "Hello, Python!"
slice_hello = text[0:5]
print(slice_hello)
slice_python = text[7:13]
print(slice_python)
slice_lo_pyt = text[3:10]
print(slice_lo_pyt)

alphabet = "abcdefghijklmnopqrstuvwxyz"
first_10 = alphabet[0:10]
print(first_10)
last_5 = alphabet[21:27]
print(last_5)
next_2 = alphabet[1::2]
print(next_2)
reversed_text = alphabet[27::-1]
print(reversed_text)

text = "hElLo, PyThOn!"
text_lower = text.lower()
print(text_lower)
text_upper = text.upper()
print(text_upper)

sentence = "this is a test sentence."
sentence_cap = sentence.capitalize()
print(sentence_cap)
sentence_title = sentence.title()
print(sentence_title)

mixed_case = "PYTHON programming IS Fun"
mixed_case_lower = mixed_case.lower()
print(mixed_case_lower)
mixed_case_upper = mixed_case.upper()
print(mixed_case_upper)
mixed_case_cap = mixed_case.capitalize()
print(mixed_case_cap)

phrase = "The quick brown fox jumps over the lazy dog"
contains_fox = "fox" in phrase
print(contains_fox)

greeting = "Hello, world!"
starts_with_hello = greeting.startswith("Hello")
print(starts_with_hello)
ends_with_world = greeting.endswith("world!")
print(ends_with_world)

text = "12345"
is_digits = text.isdigit()
print(is_digits)

text = "abc123"
is_digits = text.isdigit()
print(is_digits)

mixed_text = "Hello123"
is_alphanumeric = mixed_text.isalnum()
print(is_alphanumeric)

whitespace_text = " "
is_space = whitespace_text.isspace()
print(is_space)

text = "Привет, мир!"
new_text = text.replace("мир", "Python")
print(new_text)

sentence = "Кот сидит на крыше."
new_sentence = sentence.replace("Кот","Пес")
print(new_sentence)
new_sentence2 = new_sentence.replace("крыше", "дереве")
print(new_sentence2)

text = "Я люблю яблоки и яблоки - самые вкусные фрукты."
new_text = text.replace("яблоки", "бананы", 1)
print(new_text)
new_phrase = new_text.replace("яблоки", "бананы")
print(new_phrase)

text = "Привет, мир! Привет, люди! Привет, солнце!"
new_text = text.replace("Привет", "Здравствуй")
print(new_text)
greeting = new_text.replace("люди", "друзья")
print(greeting)

text = "   Привет, мир!   "
print(text.strip())
print(text.lstrip())
print(text.rstrip())

greeting = "   Добрый день!   "
cleaned_greeting = greeting.strip()
print(cleaned_greeting)
left_trimmed = greeting.lstrip()
print(left_trimmed)
right_trimmed = greeting.rstrip()
print(right_trimmed)

text = "  Учимся Python.   "
cleaned_text = text.strip()
print(cleaned_text)
left_trimmed = text.lstrip()
print(left_trimmed)
right_trimmed = text.rstrip()
print(right_trimmed)

sentence = "   Python   - это  круто!   "
cleaned_sentence = sentence.strip()
print(cleaned_sentence)
single_spaced_sentence = sentence.replace("__", "_")
print(single_spaced_sentence)

text = "Привет мир"
words = text.split()
print(words)

joined_text = " ".join(words)
print(joined_text)

sentence = "Python - это весело!"
words = sentence.split()
print(words)
rejoined_sentence = "_".join(words)
print(rejoined_sentence)

data = "яблоко,банан,вишня,груша"
fruits = data.split(",")
print(fruits)
fruit_list = ",".join(fruits)
print(fruit_list)

path = "home/user/documents/python/lesson1"
directories = path.split("/")
print(directories)
windows_path = "\\".join(directories)
print(windows_path)

name = "Дмитрий"
age = 28
greeting_f = f'Меня зовут {name}, мне {age} лет'
print(greeting_f)

city = "Москва"
temperature = 15.5
weather_format = f'В г.{city} сегодня прохладно, {age} градусов тепла'
print(weather_format)

product = "ноутбук"
price = 54999
product_info_percent = "Товар: %s, цена: %d" % (product, price)
print(product_info_percent)

letters = list("Hello")
print(letters)



