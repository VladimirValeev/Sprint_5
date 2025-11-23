from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from tests.conftest import BASE_URL
from utils.locators import (
    MainPageLocators,
    LoginPageLocators,
    RegisterPageLocators,
    ForgotPasswordLocators,
    ConstructorLocators,
)


def login_with_credentials(driver, email: str, password: str):
    """Общий шаг логина: заполнить форму + нажать «Войти»."""
    driver.find_element(*LoginPageLocators.EMAIL_INPUT).clear()
    driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*LoginPageLocators.PASSWORD_INPUT).clear()
    driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*LoginPageLocators.SUBMIT_BUTTON).click()

    # Ждём, что появится кнопка «Оформить заказ» в конструкторе
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(ConstructorLocators.ORDER_BUTTON)
    )
    assert driver.find_element(*ConstructorLocators.ORDER_BUTTON).is_displayed()


def test_login_from_main_login_button(driver, existing_user):
    """Вход по кнопке «Войти в аккаунт» на главной."""
    driver.get(BASE_URL)

    # Открываем форму логина
    driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()

    # Логинимся
    login_with_credentials(driver, existing_user["email"], existing_user["password"])


def test_login_from_personal_account_button(driver, existing_user):
    """Вход через кнопку «Личный кабинет»."""
    driver.get(BASE_URL)

    # Жмём «Личный кабинет» в шапке
    driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()

    # Логинимся
    login_with_credentials(driver, existing_user["email"], existing_user["password"])


def test_login_from_register_form(driver, existing_user):
    """Вход через кнопку в форме регистрации (ссылка «Войти»)."""
    driver.get(BASE_URL)

    # 1. Идём на форму логина
    driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()
    # 2. Переходим на страницу регистрации
    driver.find_element(*LoginPageLocators.REGISTER_LINK).click()
    # 3. На странице регистрации жмём «Войти»
    driver.find_element(*LoginPageLocators.LOGIN_LINK).click()

    # Логинимся
    login_with_credentials(driver, existing_user["email"], existing_user["password"])


def test_login_from_forgot_password_form(driver, existing_user):
    """Вход через кнопку в форме восстановления пароля (ссылка «Войти»)."""
    driver.get(BASE_URL)

    # 1. Открываем форму логина
    driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()
    # 2. Переходим на страницу «Восстановить пароль»
    driver.find_element(*LoginPageLocators.FORGOT_PASSWORD_LINK).click()
    # 3. На странице восстановления жмём «Войти»
    driver.find_element(*ForgotPasswordLocators.LOGIN_LINK).click()

    # Логинимся
    login_with_credentials(driver, existing_user["email"], existing_user["password"])
