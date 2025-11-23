from selenium.webdriver.support.ui import WebDriverWait
from tests.conftest import BASE_URL
from utils.locators import ConstructorLocators


def test_buns_tab_is_active_by_default(driver):
    """Проверяем, что вкладка «Булки» активна по умолчанию."""

    driver.get(BASE_URL)

    # Находим вкладку «Булки»
    buns_tab = driver.find_element(*ConstructorLocators.BUNS_TAB)

    # Ждём, пока в её классе появится "current"
    WebDriverWait(driver, 5).until(
        lambda d: "current" in d.find_element(
            *ConstructorLocators.BUNS_TAB
        ).get_attribute("class")
    )

    # Проверяем, что вкладка действительно активна
    assert "current" in buns_tab.get_attribute("class")


def test_switch_to_sauces(driver):
    """Проверяем переключение на вкладку «Соусы»."""

    driver.get(BASE_URL)

    # Кликаем по вкладке «Соусы»
    sauces_tab = driver.find_element(*ConstructorLocators.SAUCES_TAB)
    sauces_tab.click()

    # Ждём, пока она станет активной
    WebDriverWait(driver, 5).until(
        lambda d: "current" in d.find_element(
            *ConstructorLocators.SAUCES_TAB
        ).get_attribute("class")
    )

    assert "current" in sauces_tab.get_attribute("class")


def test_switch_to_fillings(driver):
    """Проверяем переключение на вкладку «Начинки»."""

    driver.get(BASE_URL)

    # Кликаем по вкладке «Начинки»
    fillings_tab = driver.find_element(*ConstructorLocators.FILLINGS_TAB)
    fillings_tab.click()

    # Ждём, пока она станет активной
    WebDriverWait(driver, 5).until(
        lambda d: "current" in d.find_element(
            *ConstructorLocators.FILLINGS_TAB
        ).get_attribute("class")
    )

    assert "current" in fillings_tab.get_attribute("class")
