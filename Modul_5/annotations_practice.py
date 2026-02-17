import pytest
from typing import List, Optional, Union

def multiply(a: int, b: int) -> int:
    return a * b

@pytest.mark.parametrize("a, b, expected", [
    (3, 4, 12),
    (-3, -4, 12),
    (3, -4, -12),
    ("age", "mail", 0),
])
def test_multiply(a, b, expected):
    assert multiply(a, b) == expected


def sum_numbers(numbers: List[int]) -> int:
    return sum(numbers)

@pytest.mark.parametrize("input_list, expected", [
    ([1, 2, 3], 6),
    ([-1, 0, 1], 0),
    (["one", "two", "three"], 0),
])
def test_sum_numbers_valid(input_list, expected):
    assert sum_numbers(input_list) == expected

def find_user(user_id: int) -> Optional[str]:
    if user_id == 1:
        return "Пользователь найден"
    return None

@pytest.mark.parametrize("user_id, expected", [
    (1, "Пользователь найден"),
    (2, None),
])
def test_find_user(user_id, expected):
    assert find_user(user_id) == expected

def process_input(value: Union[int, str]) -> str:
    return f"Ты передал: {value}"

@pytest.mark.parametrize("value, expected", [
    (6, "Ты передал: 6"),
    ("i", "Ты передал: i"),
])
def test_process_input(value, expected):
    assert process_input(value) == expected

class User:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def greet(self) -> str:
        return f"Привет, меня зовут {self.name}!"

user = User("Артем", 25)
print(user.greet())

def get_even_numbers(numbers: List[int]) -> List[int]:
    return [num for num in numbers if num % 2 == 0]

@pytest.mark.parametrize("input_list, expected", [
    ([1, 2, 3, 4, 5], [2, 4]),
    ([4, 5, 6, 7], [4, 6]),
    ([1, 3, 5], []),
    (["one", "two", "three"], ["two"]),
])
def test_get_even_numbers(input_list, expected):
    assert get_even_numbers(input_list) == expected