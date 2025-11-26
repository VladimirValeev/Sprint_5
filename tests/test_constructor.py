# tests/test_constructor.py
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from .data import BASE_URL
from utils.locators import ConstructorLocators


class TestConstructor:
    def test_buns_tab_is_active_by_default(self, driver):
        """Проверяем, что вкладка «Булки» активна по умолчанию."""
        driver.get(BASE_URL)

        buns_tab = driver.find_element(*ConstructorLocators.BUNS_TAB)
        assert "current" in buns_tab.get_attribute("class")

    def test_switch_to_sauces(self, driver):
        """Переход к вкладке «Соусы»."""
        driver.get(BASE_URL)

        sauces_tab = driver.find_element(*ConstructorLocators.SAUCES_TAB)
        sauces_tab.click()

        WebDriverWait(driver, 5).until(
            lambda d: "current"
            in d.find_element(*ConstructorLocators.SAUCES_TAB).get_attribute("class")
        )

        assert "current" in sauces_tab.get_attribute("class")

    def test_switch_to_fillings(self, driver):
        """Переход к вкладке «Начинки»."""
        driver.get(BASE_URL)

        fillings_tab = driver.find_element(*ConstructorLocators.FILLINGS_TAB)
        fillings_tab.click()

        WebDriverWait(driver, 5).until(
            lambda d: "current"
            in d.find_element(*ConstructorLocators.FILLINGS_TAB).get_attribute("class")
        )

        assert "current" in fillings_tab.get_attribute("class")
