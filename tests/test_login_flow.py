import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from tests.data import BASE_URL
from utils.locators import (
    MainPageLocators,
    LoginPageLocators,
    RegisterPageLocators,
    ForgotPasswordLocators,
)



def login_with_credentials(driver, email: str, password: str) -> None:
    """Заполняет форму логина и ждёт перехода на конструктор."""
    # Заполняем поля
    email_input = driver.find_element(*LoginPageLocators.EMAIL_INPUT)
    password_input = driver.find_element(*LoginPageLocators.PASSWORD_INPUT)

    email_input.clear()
    password_input.clear()

    email_input.send_keys(email)
    password_input.send_keys(password)

    # Жмём «Войти»
    driver.find_element(*LoginPageLocators.SUBMIT_BUTTON).click()

    # Ждём, что нас вернёт на главную с конструктором
    WebDriverWait(driver, 10).until(EC.url_to_be(BASE_URL))


class TestLoginFlow:
    """Тесты разных способов входа в аккаунт."""

    def test_login_from_main_login_button(self, driver, existing_user):
        """Вход по кнопке «Войти в аккаунт» на главной странице."""
        driver.get(BASE_URL)

        # Открываем форму логина
        driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(LoginPageLocators.SUBMIT_BUTTON)
        )

        # Логинимся
        login_with_credentials(
            driver, existing_user["email"], existing_user["password"]
        )

        assert driver.current_url == BASE_URL

    def test_login_from_personal_account_button(self, driver, existing_user):
        """Вход через кнопку «Личный кабинет» в хедере."""
        driver.get(BASE_URL)

        # Открываем форму логина
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(LoginPageLocators.SUBMIT_BUTTON)
        )

        # Логинимся
        login_with_credentials(
            driver, existing_user["email"], existing_user["password"]
        )

        assert driver.current_url == BASE_URL

    def test_login_from_register_form(self, driver, existing_user):
        """Вход через кнопку «Войти» на странице регистрации."""
        # Сразу открываем страницу регистрации
        driver.get(f"{BASE_URL}register")

        # Переходим в форму логина
        driver.find_element(*RegisterPageLocators.LOGIN_LINK).click()
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(LoginPageLocators.SUBMIT_BUTTON)
        )

        # Логинимся
        login_with_credentials(
            driver, existing_user["email"], existing_user["password"]
        )

        assert driver.current_url == BASE_URL

    def test_login_from_forgot_password_form(self, driver, existing_user):
        """Вход через кнопку «Войти» на странице восстановления пароля."""
        # Сразу открываем страницу восстановления пароля
        driver.get(f"{BASE_URL}forgot-password")

        # Переходим в форму логина
        driver.find_element(*ForgotPasswordLocators.LOGIN_LINK).click()
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(LoginPageLocators.SUBMIT_BUTTON)
        )

        # Логинимся
        login_with_credentials(
            driver, existing_user["email"], existing_user["password"]
        )

        assert driver.current_url == BASE_URL
