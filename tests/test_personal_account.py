# Переход в личный кабинет по кнопке «Личный кабинет»
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import helpers
import locators


def test_open_personal_account(driver):
    helpers.register_new_user(driver)

    driver.get("https://stellarburgers.education-services.ru/")

    WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable(locators.Locators.PERSONAL_ACCOUNT_BUTTON)
    ).click()

    # Проверяем, что попали в профиль, дождавшись нужного URL
    WebDriverWait(driver, 15).until(
        EC.url_contains("/account/profile")
    )
    assert "/account/profile" in driver.current_url