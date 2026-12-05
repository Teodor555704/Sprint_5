# Четыре способа входа в аккаунт
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import data
import locators
import helpers


def _enter_creds_and_submit(driver, email, password):
    # Заполняем форму входа и жмём «Войти»
    WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located(locators.Locators.EMAIL_INPUT)
    )
    driver.find_element(*locators.Locators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*locators.Locators.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*locators.Locators.SUBMIT_LOGIN_BUTTON).click()

    # Вход успешен, когда на главной появилась кнопка «Оформить заказ»
    WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located(locators.Locators.MAKE_ORDER_BUTTON)
    )


class TestLogin:
    """Вход в аккаунт с разных точек входа."""

    # Вход 1: по кнопке «Войти в аккаунт» на главной
    def test_login_from_main_page(self, driver):
        email, password = helpers.register_new_user(driver)
        helpers.logout(driver)

        driver.get(data.BASE_URL)
        WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable(locators.Locators.LOGIN_BUTTON_ON_MAIN)
        ).click()
        _enter_creds_and_submit(driver, email, password)

        assert driver.find_element(*locators.Locators.MAKE_ORDER_BUTTON).is_displayed()

    # Вход 2: через кнопку «Личный кабинет»
    def test_login_from_personal_account_button(self, driver):
        email, password = helpers.register_new_user(driver)
        helpers.logout(driver)

        driver.get(data.BASE_URL)
        WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable(locators.Locators.PERSONAL_ACCOUNT_BUTTON)
        ).click()
        _enter_creds_and_submit(driver, email, password)

        assert driver.find_element(*locators.Locators.MAKE_ORDER_BUTTON).is_displayed()

    # Вход 3: через кнопку «Войти» в форме регистрации
    def test_login_from_registration_form(self, driver):
        email, password = helpers.register_new_user(driver)
        helpers.logout(driver)

        driver.get(data.BASE_URL + "register")
        WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable(locators.Locators.LOGIN_LINK_FROM_FORM)
        ).click()
        _enter_creds_and_submit(driver, email, password)

        assert driver.find_element(*locators.Locators.MAKE_ORDER_BUTTON).is_displayed()

    # Вход 4: через кнопку «Войти» в форме восстановления пароля
    def test_login_from_recovery_form(self, driver):
        email, password = helpers.register_new_user(driver)
        helpers.logout(driver)

        driver.get(data.BASE_URL + "login")
        WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable(locators.Locators.FORGOT_PASSWORD_LINK)
        ).click()
        WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable(locators.Locators.LOGIN_LINK_FROM_FORM)
        ).click()
        _enter_creds_and_submit(driver, email, password)

        assert driver.find_element(*locators.Locators.MAKE_ORDER_BUTTON).is_displayed()