# Переходы из личного кабинета в конструктор: по кнопке и по логотипу
import helpers
import locators


# Переход по кнопке «Конструктор»
def test_navigate_to_constructor_by_button(driver):
    helpers.register_new_user(driver)

    driver.get("https://stellarburgers.education-services.ru/")
    driver.find_element(*locators.Locators.PERSONAL_ACCOUNT_BUTTON).click()

    driver.find_element(*locators.Locators.CONSTRUCTOR_BUTTON).click()

    assert "stellarburgers.education-services.ru/" in driver.current_url


# Переход по клику на логотип Stellar Burgers
def test_navigate_to_constructor_by_logo(driver):
    helpers.register_new_user(driver)

    driver.get("https://stellarburgers.education-services.ru/")
    driver.find_element(*locators.Locators.PERSONAL_ACCOUNT_BUTTON).click()

    driver.find_element(*locators.Locators.LOGO).click()

    assert "stellarburgers.education-services.ru/" in driver.current_url
