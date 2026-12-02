# Выход из аккаунта по кнопке «Выйти» в личном кабинете
import helpers
import locators


def test_logout_from_personal_account(driver):
    helpers.register_new_user(driver)

    driver.get("https://stellarburgers.education-services.ru/")
    driver.find_element(*locators.Locators.PERSONAL_ACCOUNT_BUTTON).click()

    driver.find_element(*locators.Locators.LOGOUT_BUTTON).click()

    # После выхода возвращаемся на страницу входа
    assert "/login" in driver.current_url