# Переход в личный кабинет по кнопке «Личный кабинет»
import helpers
import locators


def test_open_personal_account(driver):
    helpers.register_new_user(driver)

    driver.get("https://stellarburgers.education-services.ru/")
    driver.find_element(*locators.Locators.PERSONAL_ACCOUNT_BUTTON).click()

    # Проверяем, что попали в профиль
    assert "/account/profile" in driver.current_url