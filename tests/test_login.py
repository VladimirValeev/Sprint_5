# tests/test_login.py
from .data import BASE_URL
from utils.locators import MainPageLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestLogin:
    def test_generated_user(self, user_data):
        """Проверяем генерацию логина и пароля."""
        email = user_data["email"]
        password = user_data["password"]

        print("Логин:", email)
        print("Пароль:", password)

        assert "@" in email
        assert len(password) >= 8

    def test_open_stellar_burgers_main_page(self, driver):
        """Открываем главную страницу и проверяем URL."""
        driver.get(BASE_URL)
        current_url = driver.current_url
        print("Текущий URL:", current_url)

        assert "stellarburgers.education-services.ru" in current_url

        # Заодно проверим, что видна кнопка «Войти в аккаунт»
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(MainPageLocators.LOGIN_BUTTON)
        )
