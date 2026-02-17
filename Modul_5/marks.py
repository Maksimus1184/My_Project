import pytest

#Пропускает тест без условий.
@pytest.mark.skip(reason="Временно отключён")
def test_example():
    assert 1 + 1 == 2

#Пропускает тест, если условие истинно.
skip_test = True

@pytest.mark.skipif(skip_test, reason="Тест отключён вручную")
def test_skipif_demo():
    assert True

#Обозначает, что тест ожидаемо должен упасть. Полезен при наличии известных багов, нестабильных тестов.
@pytest.mark.xfail(reason="Функция ещё не реализована")
def test_future_feature():
    assert 1 == 2


'''Позволяет подключить фикстуру без явного указания её в аргументах функции.
Вариант 1 — декоратор:'''

@pytest.fixture
def setup_data():
    print("Setup")

@pytest.mark.usefixtures("setup_data")
def test_with_usefixtures():
    assert True

#Вариант 2 — аргумент:
@pytest.fixture
def setup_data():
    print("Setup")

def test_with_fixture(setup_data):
    assert True

"""Иногда бывает нужно отключить (или наоборот — отметить) все тесты в одном файле. Например, если целый набор нестабилен или связан с временно недоступным сервисом.
Если необходимо навесить метку на все тесты в модуле (файле), можно использовать переменную `pytestmark`:"""

pytestmark = pytest.mark.skip(reason="TASK-1234: Тесты временно отключены из-за нестабильности")

def test_one():
    assert True

def test_two():
    assert True

""" - `smoke` — базовые проверки
    - `regression` — регрессионные тесты
    - `healthcheck` — статусы сервисов
    - `slow` — медленные тесты
    - `integration`, `ui`, `api` — по типу"""

"""Часто в проектах появляются нестабильные тесты — так называемые flaky-тесты. Они могут то проходить, то падать без изменения кода. Для временной изоляции таких тестов можно использовать метку flaky, чтобы легко фильтровать их при запуске и анализе.
Пример:"""

@pytest.mark.flaky
def test_random_fail():
    import random
    assert random.choice([True, False])

"""Иногда flaky-тесты можно временно стабилизировать, добавив повторный запуск. Это особенно актуально, если нестабильность вызвана внешними факторами: нестабильным API, задержками в сети, нестабильными таймингами UI.
Для этого можно использовать плагин [`pytest-rerunfailures`](https://pypi.org/project/pytest-rerunfailures/):

pip install pytest-rerunfailures"""

@pytest.mark.flaky
@pytest.mark.flaky(reruns=2, reruns_delay=1)
def test_maybe_fails():
    import random
    assert random.choice([True, False])

"""Это значит: если тест упал — попробуй ещё 2 раза, делая паузу 1 секунду."""
