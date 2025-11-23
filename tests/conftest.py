import pytest
import random
import string

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService

# Базовый URL проекта
BASE_URL = "https://stellarburgers.education-services.ru/"


# -----------------------
# Фикстура браузера (ТОЛЬКО CHROME)
# -----------------------
@pytest.fixture
def driver():
    """Запускает Chrome перед тестом и закрывает после теста."""
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1920,1080")

    service = ChromeService()   # если chromedriver в PATH, этого достаточно
    driver = webdriver.Chrome(service=service, options=options)

    driver.maximize_window()
    yield driver
    driver.quit()


# -----------------------
# Уже зарегистрированный пользователь
# -----------------------
@pytest.fixture
def existing_user():
    """Заранее зарегистрированный пользователь для тестов логина."""
    return {
        "email": "vladimir_valeev_34_123@yandex.ru",
        "password": "123456",
    }


# -----------------------
# Генераторы email и пароля
# -----------------------
@pytest.fixture
def random_email():
    """Генератор случайной почты для регистрации."""
    number = random.randint(1000, 9999)
    return f"vladimir_valeev_34_{number}@yandex.ru"


@pytest.fixture
def random_password():
    """Генератор случайного пароля."""
    chars = string.ascii_letters + string.digits
    return "".join(random.choices(chars, k=10))


# -----------------------
# Фикстура, отдающая сразу готовый набор данных для регистрации
# -----------------------
@pytest.fixture
def user_data(random_email, random_password):
    """Структура с email и паролем для регистрации."""
    return {
        "email": random_email,
        "password": random_password,
    }
