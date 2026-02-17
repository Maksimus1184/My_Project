from venv import logger
from pydantic import BaseModel
from enum import Enum

class User(BaseModel):  # Создается класс User с помощью BaseModel от pydantic и указывается
    name: str       # что имя должно быть строкой
    age: int        # возраст должен быть числом
    adult: bool     # поле совершенолетие должно быть булевым значением


def get_user():  # функция get_user возвращает обьект dict с следущими полями
    return {
        "name": "Alice",
        "age": 25,
        "adult": "true"
    }


def test_user_data():
    user = User(**get_user())  # Проверяем возможность конвертации данных и соответствия типов данных с помощью Pydantic
    assert user.name == "Alice"  # Возможность дополнительных проверок
    logger.info(f"{user.name=} {user.age=} {user.adult=}")  # а также возможность удобного взаимодействия


class ProductType(str, Enum):
    CLOTHING = "Одежда"
    SHOES = "Обувь"

class Product(BaseModel):
    name: str
    price: float
    in_stock: bool
    product_type: ProductType

def test_product():
    # 1. Создаём объект
    product = Product(name="Футболка", price=1500, in_stock=True, product_type=ProductType.CLOTHING)

    # 2. Сериализация в JSON
    json_data = product.model_dump_json()
    print(json_data)  # Вывод JSON

    # 3. Десериализация из JSON
    new_product = Product.model_validate_json(json_data)

    # 4. Вывод объекта на экран
    print(new_product)  # Простой вывод всего объекта
