import requests  # Импортируем библиотеку
import time
from requests.auth import HTTPBasicAuth
# Делаем GET запрос к API
response = requests.get('https://restful-booker.herokuapp.com/booking')

# Смотрим, что нам пришло
print(f"Статус ответа: {response.status_code}")
print(f"Тело ответа: {response.text}")


response = requests.get('https://restful-booker.herokuapp.com/booking')

data = response.json()

# Тело ответа в словаре
print(f"Тело ответа: {data}")
print(f"можно обратиться по ключу, например к первому элементу: {data[0]}")

"""
response = requests.get(f'https://restful-booker.herokuapp.com/booking?firstname=Sally')
"""
response = requests.get(f'https://restful-booker.herokuapp.com/booking',
                        params={'firstname': 'Sally'})

data = response.json()

# Тело ответа в словаре
print(f"Тело ответа: {data}")


# Создаём словарь с заголовками
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    'Accept': 'application/json'
}

# Передаём заголовки в запрос
response = requests.get(
    'https://restful-booker.herokuapp.com/booking',
    headers=headers
)

data = {
    "firstname": "Jim",
    "lastname": "Brown",
    "totalprice": 111,
    "depositpaid": True,
    "bookingdates": {
        "checkin": "2025-01-04",
        "checkout": "2025-01-15"
    },
    "additionalneeds": "Breakfast"
}

# отправляем наш запрос
response = requests.post(
    'https://restful-booker.herokuapp.com/booking', json=data)

print(response.json())

url = "https://httpbin.org/get"
response = requests.get(url)

print(f"Status Code: {response.status_code}")
print(f"Headers: {response.headers}")
print(f"Content (bytes): {response.content}")
print(f"Text (string): {response.text}")
print(f"URL: {response.url}")
print(f"History: {response.history}")
print(f"Cookies: {response.cookies}")
print(f"Encoding: {response.encoding}")
print(f"Elapsed Time: {response.elapsed}")
print(f"Request: {response.request}")
print(f"Reason: {response.reason}")


url = "https://httpbin.org/get"  # Простой эндпоинт, возвращающий информацию о запросе
response = requests.get(url)

if response.status_code == 200: # Проверяем успешность запроса
    print(f"Текст ответа:\n{response.text}") # Выводим текст ответа
else:
    print(f"Ошибка запроса: {response.status_code}")
    print(f"Текст ошибки:\n{response.text}") # Выводим текст ошибки, если она


url = "https://httpbin.org/json"
response = requests.get(url)
data = response.json()
print(type(data))
print(data)
print(data['slideshow']['author'])


urls = [
    "https://httpbin.org/json",  # Нормальный JSON
    "https://httpbin.org/status/204", # Пустой ответ
    "https://httpbin.org/status/500",  # Ошибка 500
    "https://httpbin.org/html", # HTML
]

for url in urls:
    print(f"URL: {url}")
    response = requests.get(url)
    print(f"Status code: {response.status_code}")
    try:
        data = response.json()
        print(f"JSON data: {data}")
    except requests.exceptions.JSONDecodeError:
        print(f"Ошибка декодирования JSON. Текст ответа: {response.text}") # Выводим первые 100 символов
    except Exception as e:
        print(f"Другая ошибка: {e}")
    print("-" * 20)

s = requests.Session()

# Первый запрос (сервер устанавливает cookie)
response1 = s.get('https://httpbin.org/cookies/set/sessioncookie/123456789')
print(response1.text)

# Второй запрос (cookie автоматически отправляется)
response2 = s.get('https://httpbin.org/cookies')
print(response2.json()) # Видим, что cookie был отправлен


url = "https://httpbin.org/get"
num_requests = 10

print("Запросы с использованием сессии:")
start_time = time.time()

session = requests.Session()  # Создаем сессию
try:
    for i in range(num_requests):
        response = session.get(url)
        response.raise_for_status()
except Exception as e:
    print(f"ошибка: {e}")
finally:
    session.close()  # закрываем сессию
end_time = time.time()
print(f"Время выполнения с сессией: {end_time - start_time:.4f} секунд\n")

# Запросы БЕЗ использования сессии:
print("Запросы БЕЗ использования сессии:")
start_time = time.time()
try:
    for i in range(num_requests):
        response = requests.get(url)
        response.raise_for_status()
except Exception as e:
    print(f"Ошибка: {e}")
end_time = time.time()
print(f"Время выполнения без сессии: {end_time - start_time:.4f} секунд"""


"""url = "https://httpbin.org/basic-auth/user/passwd"  # URL, требующий Basic Auth

response = requests.get(url, auth=HTTPBasicAuth('user', 'passwd'))

print(f"Status code: {response.status_code}")
print(response.json())


url = "https://httpbin.org/bearer"
token = "my_secret_token"
headers = {'Authorization': f'Bearer {token}'}

response = requests.get(url, headers=headers)

print(f"Status code: {response.status_code}")
print(response.json())


url = "https://httpbin.org/headers"
api_key = "my_api_key"
headers = {'X-API-Key': api_key}

response = requests.get(url, headers=headers)

print(f"Status code: {response.status_code}")
print(response.json()) # В json будет информация о переданных заголовках, включая X-API-Key


url = "https://httpbin.org/get"
api_key = "my_api_key"
params = {'api_key': api_key}

response = requests.get(url, params=params)

print(f"Status code: {response.status_code}")
print(response.json()) # В json будет информация о переданных параметрах, включая api_key


REFRESH_TOKEN_URL = "https://example.com/api/token/refresh"

refresh_token = "YOUR_REFRESH_TOKEN"

def refresh_access_token(refresh_token):

    data = {"refresh_token": refresh_token}
    response = requests.post(REFRESH_TOKEN_URL, json=data)

    if response.status_code == 200:
        new_access_token = response.json().get("access_token")
        new_refresh_token = response.json().get("refresh_token")
        return new_access_token, new_refresh_token
    else:
        print(f"Ошибка обновления токена: {response.status_code}")
        return None, None

# Получаем оба токена
new_access_token, new_refresh_token = refresh_access_token(refresh_token)

if new_access_token:
    print(f"Новый access токен: {new_access_token}")
    if new_refresh_token:
        print(f"Новый refresh токен: {new_refresh_token}")

    # Дальше суем в заголовок/куки - в зависимости от реализации
    headers = {"Authorization": f"Bearer {new_access_token}"}
    response = requests.get("https://example.com/api/protected", headers=headers)


auth_url = 'https://api.example.com/oauth2/token'
client_id = 'your_client_id'
client_secret = 'your_client_secret'

data = {
    'grant_type': 'client_credentials',
    'client_id': client_id,
    'client_secret': client_secret
}

# Получаем токен
token_response = requests.post(auth_url, data=data)
access_token = token_response.json().get('access_token')

# используем
headers = {
    'Authorization': f'Bearer {access_token}'
}

response = requests.get('https://api.example.com/secure-data', headers=headers)

if response.status_code == 200:
    print("Авторизация через OAuth2 успешна!")
    print(response.json())