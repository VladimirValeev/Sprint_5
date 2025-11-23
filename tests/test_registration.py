from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from conftest import BASE_URL
from utils.locators import (
    MainPageLocators,
    LoginPageLocators,
    RegisterPageLocators,
)


def open_register_page(driver):
    """Вспомогательная функция: открыть форму регистрации."""
    driver.get(BASE_URL)
    # Открываем форму логина
    driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()
    # Переходим на форму регистрации
    driver.find_element(*LoginPageLocators.REGISTER_LINK).click()


def test_success_registration(driver, random_email, random_password):
    """
    Успешная регистрация:
    - Имя не пустое
    - Email в формате логин@домен
    - Пароль минимум 6 символов
    """

    open_register_page(driver)

    driver.find_element(*RegisterPageLocators.NAME_INPUT).send_keys("Вова Тест")
    driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(random_email)
    driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys(random_password)

    driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()

    # После успешной регистрации должна открыться форма логина
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(LoginPageLocators.SUBMIT_BUTTON)
    )

    assert driver.find_element(*LoginPageLocators.SUBMIT_BUTTON).is_displayed()


def test_registration_error_on_short_password(driver, random_email):
    """
    Ошибка при некорректном пароле:
    - Пароль короче 6 символов
    - Появляется текст «Некорректный пароль»
    - Пользователь остаётся на странице регистрации
    """

    open_register_page(driver)

    driver.find_element(*RegisterPageLocators.NAME_INPUT).send_keys("Вова Тест")
    driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(random_email)

    # Специально короткий пароль: 5 символов
    driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys("12345")

    driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()

    # Ждём появления ошибки
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(RegisterPageLocators.ERROR_MESSAGE)
    )

    error_text = driver.find_element(*RegisterPageLocators.ERROR_MESSAGE).text

    assert error_text == "Некорректный пароль"
    # Дополнительно убедимся, что мы всё ещё на странице регистрации
    assert "register" in driver.current_url
