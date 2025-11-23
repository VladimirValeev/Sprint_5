from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from conftest import BASE_URL
from utils.locators import (
    MainPageLocators,
    LoginPageLocators,
    ProfileLocators,
    ConstructorLocators,
)
from test_login_flow import login_with_credentials


def login_and_open_profile(driver, existing_user):
    """Логинимся и открываем личный кабинет."""

    # Открываем главную страницу
    driver.get(BASE_URL)

    # Открываем форму логина
    driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()

    # Вводим логин и пароль и жмём «Войти»
    login_with_credentials(driver, existing_user["email"], existing_user["password"])

    # Переходим в личный кабинет
    driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()

    # Ждём появления кнопки «Выход» — признак, что страница профиля открыта
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(ProfileLocators.LOGOUT_BUTTON)
    )


def test_open_personal_account_from_header(driver, existing_user):
    """Проверяем переход в личный кабинет по кнопке «Личный кабинет»."""

    login_and_open_profile(driver, existing_user)

    # Проверяем, что есть кнопка «Выход» и мы на странице аккаунта
    assert driver.find_element(*ProfileLocators.LOGOUT_BUTTON).is_displayed()
    assert "account" in driver.current_url


def test_go_to_constructor_from_profile_by_button(driver, existing_user):
    """Переход из личного кабинета в конструктор по кнопке «Конструктор»."""

    login_and_open_profile(driver, existing_user)

    # Ждём, пока кнопка «Конструктор» станет кликабельной, и кликаем по ней
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(MainPageLocators.CONSTRUCTOR_BUTTON)
    ).click()

    # Ждём, пока вернёмся на главную (конструктор)
    WebDriverWait(driver, 10).until(
        lambda d: "stellarburgers.education-services.ru" in d.current_url
    )

    # Проверяем, что видим вкладку «Булки» конструктора
    assert driver.find_element(*ConstructorLocators.BUNS_TAB).is_displayed()
    assert "account" not in driver.current_url


def test_go_to_constructor_from_profile_by_logo(driver, existing_user):
    """Переход из личного кабинета в конструктор по логотипу Stellar Burgers."""

    login_and_open_profile(driver, existing_user)

    # Ждём, пока логотип станет кликабельным, и кликаем
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(MainPageLocators.LOGO_BUTTON)
    ).click()

    # Ждём, пока вернёмся на главную
    WebDriverWait(driver, 10).until(
        lambda d: "stellarburgers.education-services.ru" in d.current_url
    )

    assert driver.find_element(*ConstructorLocators.BUNS_TAB).is_displayed()
    assert "account" not in driver.current_url


def test_logout_from_personal_account(driver, existing_user):
    """Выход из аккаунта по кнопке «Выход» в личном кабинете."""

    login_and_open_profile(driver, existing_user)

    # Жмём кнопку «Выход»
    driver.find_element(*ProfileLocators.LOGOUT_BUTTON).click()

    # Ждём появления кнопки «Войти» на форме логина
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(LoginPageLocators.SUBMIT_BUTTON)
    )

    # Проверяем, что снова видим форму входа
    assert driver.find_element(*LoginPageLocators.SUBMIT_BUTTON).is_displayed()
