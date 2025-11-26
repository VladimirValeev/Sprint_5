# tests/test_personal_account.py

import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from tests.data import BASE_URL
from utils.locators import (
    MainPageLocators,
    LoginPageLocators,
    ProfileLocators,
    ConstructorLocators,
)


def login_with_credentials(driver, email: str, password: str) -> None:
    """Заполняет форму логина и дожидается перехода на главную."""
    driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*LoginPageLocators.SUBMIT_BUTTON).click()

    # Ждём, пока откроется главная страница (урл == BASE_URL)
    WebDriverWait(driver, 10).until(EC.url_to_be(BASE_URL))


def login_and_open_profile(driver, email: str, password: str) -> None:
    """
    Логинится через «Личный кабинет» в хедере
    и дожидается открытия личного кабинета.
    """
    # Открываем главную
    driver.get(BASE_URL)

    # Открываем форму логина через «Личный кабинет»
    driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(LoginPageLocators.SUBMIT_BUTTON)
    )

    # Логинимся
    login_with_credentials(driver, email, password)

    # После логина снова жмём «Личный кабинет» — попадаем в профиль
    driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()

    # Ждём, пока появится кнопка «Выход» в профиле
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(ProfileLocators.LOGOUT_BUTTON)
    )


class TestPersonalAccount:
    """Тесты личного кабинета."""

    def test_open_personal_account(self, driver, existing_user):
        """Переход в личный кабинет по клику на «Личный кабинет»."""
        login_and_open_profile(
            driver, existing_user["email"], existing_user["password"]
        )

        # Проверяем, что мы реально в личном кабинете
        assert driver.find_element(*ProfileLocators.LOGOUT_BUTTON).is_displayed()

    def test_go_to_constructor_from_profile_by_button(self, driver, existing_user):
        """Переход в конструктор по кнопке «Конструктор» из личного кабинета."""
        login_and_open_profile(
            driver, existing_user["email"], existing_user["password"]
        )

        # Жмём «Конструктор» в хедере
        driver.find_element(*MainPageLocators.CONSTRUCTOR_BUTTON).click()

        # Ждём, пока откроется конструктор (доступна вкладка «Булки»)
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(ConstructorLocators.BUNS_TAB)
        )

        assert driver.current_url == BASE_URL

    def test_go_to_constructor_from_profile_by_logo(self, driver, existing_user):
        """Переход в конструктор по клику на логотип Stellar Burgers из личного кабинета."""
        login_and_open_profile(
            driver, existing_user["email"], existing_user["password"]
        )

        # Жмём на логотип
        driver.find_element(*MainPageLocators.LOGO_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(ConstructorLocators.BUNS_TAB)
        )

        assert driver.current_url == BASE_URL

    def test_logout_from_personal_account(self, driver, existing_user):
        """Выход по кнопке «Выйти» в личном кабинете."""
        login_and_open_profile(
            driver, existing_user["email"], existing_user["password"]
        )

        # Жмём «Выход»
        driver.find_element(*ProfileLocators.LOGOUT_BUTTON).click()

        # Ждём, пока снова появится форма логина
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(LoginPageLocators.SUBMIT_BUTTON)
        )

        # Убеждаемся, что форма логина видна
        assert driver.find_element(*LoginPageLocators.SUBMIT_BUTTON).is_displayed()
