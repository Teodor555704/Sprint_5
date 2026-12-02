# Четыре способа входа в аккаунт
import time

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

import data
import locators
import helpers


def _enter_creds_and_submit(driver, email, password):
    # Заполняем форму входа и жмём «Войти»
    WebDriverWait(driver, 10).until(
        expected_conditions.visibility_of_element_located(locators.Locators.EMAIL_INPUT)
    )
    driver.find_element(*locators.Locators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*locators.Locators.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*locators.Locators.SUBMIT_LOGIN_BUTTON).click()
    time.sleep(1)


# Вход 1: по кнопке «Войти в аккаунт» на главной
def test_login_from_main_page(driver):
    email, password = helpers.register_new_user(driver)

    driver.get(data.BASE_URL)
    driver.find_element(*locators.Locators.LOGIN_BUTTON_ON_MAIN).click()
    _enter_creds_and_submit(driver, email, password)

    assert driver.find_element(*locators.Locators.MAKE_ORDER_BUTTON).is_displayed()


# Вход 2: через кнопку «Личный кабинет»
def test_login_from_personal_account_button(driver):
    email, password = helpers.register_new_user(driver)

    driver.get(data.BASE_URL)
    driver.find_element(*locators.Locators.PERSONAL_ACCOUNT_BUTTON).click()
    _enter_creds_and_submit(driver, email, password)

    assert driver.find_element(*locators.Locators.MAKE_ORDER_BUTTON).is_displayed()


# Вход 3: через кнопку «Войти» в форме регистрации
def test_login_from_registration_form(driver):
    email, password = helpers.register_new_user(driver)

    driver.get(data.BASE_URL + "register")
    driver.find_element(*locators.Locators.LOGIN_LINK_FROM_FORM).click()
    _enter_creds_and_submit(driver, email, password)

    assert driver.find_element(*locators.Locators.MAKE_ORDER_BUTTON).is_displayed()


# Вход 4: через кнопку «Войти» в форме восстановления пароля
def test_login_from_recovery_form(driver):
    email, password = helpers.register_new_user(driver)

    driver.get(data.BASE_URL + "login")
    driver.find_element(*locators.Locators.FORGOT_PASSWORD_LINK).click()
    driver.find_element(*locators.Locators.LOGIN_LINK_FROM_FORM).click()
    _enter_creds_and_submit(driver, email, password)

    assert driver.find_element(*locators.Locators.MAKE_ORDER_BUTTON).is_displayed()