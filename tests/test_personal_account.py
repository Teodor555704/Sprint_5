# Переход в личный кабинет по кнопке «Личный кабинет»
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import data
import helpers
import locators


class TestPersonalAccount:
    """Переход в личный кабинет."""

    def test_open_personal_account(self, driver):
        helpers.register_new_user(driver)

        driver.get(data.BASE_URL)

        WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable(locators.Locators.PERSONAL_ACCOUNT_BUTTON)
        ).click()

        # Проверяем, что попали в профиль, дождавшись нужного URL
        WebDriverWait(driver, 15).until(
            EC.url_contains("/account/profile")
        )
        assert "/account/profile" in driver.current_url