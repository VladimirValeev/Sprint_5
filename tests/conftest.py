# tests/conftest.py
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from .data import BASE_URL, EXISTING_USER
from utils.generators import generate_email, generate_password


# -----------------------
# Фикстура браузера
# -----------------------
@pytest.fixture
def driver(request):
    """Запускает браузер перед тестом и закрывает после."""
    browser = request.config.getoption("--browser")

    if browser == "firefox":
        options = FirefoxOptions()
        options.add_argument("--width=1280")
        options.add_argument("--height=720")
        drv = webdriver.Firefox(options=options)
    else:
        # по умолчанию — Chrome
        options = ChromeOptions()
        options.add_argument("--window-size=1280,720")
        drv = webdriver.Chrome(options=options)

    drv.get(BASE_URL)

    yield drv

    drv.quit()


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Browser to run tests: chrome or firefox",
    )


# -----------------------
# Тестовые данные
# -----------------------
@pytest.fixture
def existing_user():
    """Заранее зарегистрированный пользователь для тестов логина."""
    return EXISTING_USER


@pytest.fixture
def random_email():
    """Случайный email для регистрации."""
    return generate_email(domain="yandex.ru", length=10)


@pytest.fixture
def random_password():
    """Случайный пароль для регистрации."""
    return generate_password(length=10)


@pytest.fixture
def user_data(random_email, random_password):
    """Готовая структура с логином и паролем."""
    return {
        "email": random_email,
        "password": random_password,
    }
