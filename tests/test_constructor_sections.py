from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

import data
import locators


class TestConstructorSections:
    """Переключение вкладок конструктора: Булки, Соусы, Начинки."""

    def test_switch_to_buns_section(self, driver):
        # По умолчанию активна вкладка «Булки»,
        # поэтому сначала уходим на «Соусы», потом возвращаемся
        driver.get(data.BASE_URL)

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(locators.Locators.TAB_SAUCES)
        ).click()
        WebDriverWait(driver, 10).until(
            EC.text_to_be_present_in_element(locators.Locators.ACTIVE_TAB, "Соусы")
        )

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(locators.Locators.TAB_BUNS)
        ).click()
        WebDriverWait(driver, 10).until(
            EC.text_to_be_present_in_element(locators.Locators.ACTIVE_TAB, "Булки")
        )

        active_tab = driver.find_element(*locators.Locators.ACTIVE_TAB)
        assert active_tab.text == "Булки"

    def test_switch_to_sauces_section(self, driver):
        driver.get(data.BASE_URL)

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(locators.Locators.TAB_SAUCES)
        ).click()
        WebDriverWait(driver, 10).until(
            EC.text_to_be_present_in_element(locators.Locators.ACTIVE_TAB, "Соусы")
        )

        active_tab = driver.find_element(*locators.Locators.ACTIVE_TAB)
        assert active_tab.text == "Соусы"

    def test_switch_to_fillings_section(self, driver):
        driver.get(data.BASE_URL)

        fillings_tab = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(locators.Locators.TAB_FILLINGS)
        )
        # Кликаем через JavaScript, чтобы клик не перехватил перекрывающий элемент
        driver.execute_script("arguments[0].click();", fillings_tab)

        WebDriverWait(driver, 15).until(
            EC.text_to_be_present_in_element(locators.Locators.ACTIVE_TAB, "Начинки")
        )

        active_tab = driver.find_element(*locators.Locators.ACTIVE_TAB)
        assert active_tab.text == "Начинки"