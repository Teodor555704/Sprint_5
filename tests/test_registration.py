# Тесты регистрации: успешная регистрация и ошибка при коротком пароле
import time

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

import data
import locators
import generator
import helpers


# Успешная регистрация: имя не пустое, email в верном формате, пароль от 6 символов
def test_successful_registration(driver):
    email = generator.generate_email()
    password = generator.generate_password()

    driver.get(data.BASE_URL + "login")
    driver.find_element(*locators.Locators.REGISTER_LINK).click()

    WebDriverWait(driver, 10).until(
        expected_conditions.visibility_of_element_located(locators.Locators.NAME_INPUT)
    )

    driver.find_element(*locators.Locators.NAME_INPUT).send_keys(data.USER_NAME)
    driver.find_element(*locators.Locators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*locators.Locators.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*locators.Locators.REGISTER_BUTTON).click()

    # После успешной регистрации открывается страница входа
    WebDriverWait(driver, 10).until(
        expected_conditions.url_contains("login")
    )
    time.sleep(1)

    # Проверяем, что новый пользователь реально может войти
    helpers.login(driver, email, password)
    assert driver.find_element(*locators.Locators.MAKE_ORDER_BUTTON).is_displayed()


# Ошибка при некорректном пароле: вводим 3 символа вместо шести
def test_registration_short_password_error(driver):
    email = generator.generate_email()

    driver.get(data.BASE_URL + "login")
    driver.find_element(*locators.Locators.REGISTER_LINK).click()

    WebDriverWait(driver, 10).until(
        expected_conditions.visibility_of_element_located(locators.Locators.NAME_INPUT)
    )

    driver.find_element(*locators.Locators.NAME_INPUT).send_keys(data.USER_NAME)
    driver.find_element(*locators.Locators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*locators.Locators.PASSWORD_INPUT).send_keys("123")
    driver.find_element(*locators.Locators.REGISTER_BUTTON).click()

    error = WebDriverWait(driver, 10).until(
        expected_conditions.visibility_of_element_located(
            locators.Locators.PASSWORD_ERROR_MESSAGE
        )
    )
    assert error.is_displayed()