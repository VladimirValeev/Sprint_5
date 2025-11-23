from utils.locators import MainPageLocators
from tests.conftest import BASE_URL


def test_generated_user(user_data):
    email = user_data["email"]
    password = user_data["password"]

    print("Логин:", email)
    print("Пароль:", password)

    assert "@" in email
    assert len(password) >= 8


def test_open_stellar_burgers_main_page(driver):
    """Открываем главную страницу Stellar Burgers и проверяем URL"""
    driver.get(BASE_URL)
    current_url = driver.current_url
    print("Текущий URL:", current_url)

    # просто проверим, что мы на том домене
    assert "stellarburgers.education-services.ru" in current_url
