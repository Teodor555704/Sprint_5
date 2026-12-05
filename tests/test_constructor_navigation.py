# Переходы из личного кабинета в конструктор: по кнопке и по логотипу
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

import data
import helpers
import locators


class TestConstructorNavigation:
    """Возврат в конструктор из личного кабинета."""

    def test_navigate_to_constructor_by_button(self, driver):
        helpers.register_new_user(driver)

        driver.get(data.BASE_URL)
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(locators.Locators.PERSONAL_ACCOUNT_BUTTON)
        ).click()

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(locators.Locators.CONSTRUCTOR_BUTTON)
        ).click()

        # После клика должны вернуться на главную с кнопкой «Оформить заказ»
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(locators.Locators.MAKE_ORDER_BUTTON)
        )
        assert data.BASE_URL in driver.current_url

    def test_navigate_to_constructor_by_logo(self, driver):
        helpers.register_new_user(driver)

        driver.get(data.BASE_URL)
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(locators.Locators.PERSONAL_ACCOUNT_BUTTON)
        ).click()

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(locators.Locators.LOGO)
        ).click()

        # После клика должны вернуться на главную с кнопкой «Оформить заказ»
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(locators.Locators.MAKE_ORDER_BUTTON)
        )
        assert data.BASE_URL in driver.current_url