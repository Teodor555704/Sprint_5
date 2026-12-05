# Выход из аккаунта по кнопке «Выйти» в личном кабинете
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import data
import helpers
import locators


class TestLogout:
    """Выход из аккаунта."""

    def test_logout_from_personal_account(self, driver):
        helpers.register_new_user(driver)

        driver.get(data.BASE_URL)

        WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable(locators.Locators.PERSONAL_ACCOUNT_BUTTON)
        ).click()

        # Ждём загрузки профиля, прежде чем искать кнопку «Выйти»
        WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable(locators.Locators.LOGOUT_BUTTON)
        ).click()

        # После выхода возвращаемся на страницу входа
        WebDriverWait(driver, 15).until(
            EC.url_contains("/login")
        )
        assert "/login" in driver.current_url