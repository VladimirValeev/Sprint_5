# tests/test_registration.py
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from .data import BASE_URL
from utils.locators import MainPageLocators, RegisterPageLocators, LoginPageLocators


class TestRegistration:
    def test_success_registration(self, driver, random_email, random_password):
        """Успешная регистрация с валидным паролем."""
        driver.get(BASE_URL)

        # 1. На главной жмём «Личный кабинет» → форма логина
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()

        # 2. На форме логина жмём «Зарегистрироваться»
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(LoginPageLocators.REGISTER_LINK)
        )
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()

        # 3. Заполняем форму
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(RegisterPageLocators.NAME_INPUT)
        )
        driver.find_element(*RegisterPageLocators.NAME_INPUT).send_keys("Вова Тестировщик")
        driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(random_email)
        driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys(random_password)

        # 4. Жмём «Зарегистрироваться»
        driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()

        # 5. Ждём, что откроется форма логина
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(LoginPageLocators.SUBMIT_BUTTON)
        )
        assert "login" in driver.current_url

    def test_registration_error_on_short_password(self, driver, random_email):
        """Ошибка при пароле короче 6 символов."""
        driver.get(BASE_URL)
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(LoginPageLocators.REGISTER_LINK)
        )
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(RegisterPageLocators.NAME_INPUT)
        )
        driver.find_element(*RegisterPageLocators.NAME_INPUT).send_keys("Вова Тест")
        driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(random_email)
        driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys("12345")  # короткий

        driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()

        # Ждём появления ошибки под полем пароля
        error_text = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(RegisterPageLocators.ERROR_MESSAGE)
        ).text

        assert error_text == "Некорректный пароль"
        assert "register" in driver.current_url
