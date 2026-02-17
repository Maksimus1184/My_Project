my_dict = {
	"name": "Alice",
	"age": 25,
	"city": "Phuket"
	}

print(my_dict["name"])
print(my_dict["age"])
print(my_dict.get("age"))

my_dict["city"] = "Moscow"
print(my_dict)

# pop
removed_value = my_dict.pop("age")
print(removed_value)
print(my_dict)

# del
del my_dict["city"]
print(my_dict)

# clear
my_dict.clear()
print(my_dict)

dict1 = {"name": "Alice", "age": 25}
dict2 = {"city": "New York", "age": 30}

result = dict1 | dict2
print(result)

users = {
    "Alice": {
        "phone": "+971478745",
        "email": "alice12@gmail.com"
    },
    "Bob": {
        "phone": "+876390444",
        "email": "bob@gmail.com",
        "skype": "bob123"
    }
}
extracted_email = users["Alice"]["email"]
print(extracted_email)  # alice12@gmail.com

my_dict = {"name": "Мах", "age": 41, "email": "maksimus1_84@mail.ru"}
my_new_dict = my_dict.copy()
print(my_new_dict)
assert my_dict== my_new_dict, "Словари не идентичны"
assert my_dict is not my_new_dict, "Словари - это один и тот же объект"
print("Тесты пройдены успешно!")
my_dict ["phone"] = ["+79035037142"]
print(my_dict["phone"])
my_dict ["phone"] = ["+790*****142"]
print(my_dict["phone"])

my_home = {
    "home": {
        "country": "Russia",
        "city": "Khimki",
        "railway_station": "Skhodnya"
    }
}
my_work = {
    "work": {
        "country": "Russia",
        "city": "Moskow",
        "railway_station": "Ostankino"
    }
}
result = my_home.update(my_work)
print(my_home)
my_city_home = my_home ["home"]["city"]
print(my_city_home)
