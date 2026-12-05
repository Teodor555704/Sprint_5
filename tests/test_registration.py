# Тесты регистрации: успешная регистрация и ошибка при коротком пароле
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import data
import locators
import generator
import helpers


class TestRegistration:
    """Регистрация нового пользователя."""

    # Успешная регистрация: имя не пустое, email в верном формате, пароль от 6 символов
    def test_successful_registration(self, driver):
        email = generator.generate_email()
        password = generator.generate_password()

        driver.get(data.BASE_URL + "login")
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(locators.Locators.REGISTER_LINK)
        ).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(locators.Locators.NAME_INPUT)
        )

        driver.find_element(*locators.Locators.NAME_INPUT).send_keys(data.USER_NAME)
        driver.find_element(*locators.Locators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*locators.Locators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*locators.Locators.REGISTER_BUTTON).click()

        # После успешной регистрации открывается страница входа
        WebDriverWait(driver, 10).until(
            EC.url_contains("login")
        )

        # Проверяем, что новый пользователь реально может войти
        helpers.login(driver, email, password)
        assert driver.find_element(*locators.Locators.MAKE_ORDER_BUTTON).is_displayed()

    # Ошибка при некорректном пароле: на один символ короче допустимого
    def test_registration_short_password_error(self, driver):
        email = generator.generate_email()
        short_password = "a" * (data.MIN_PASSWORD_LENGTH - 1)

        driver.get(data.BASE_URL + "login")
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(locators.Locators.REGISTER_LINK)
        ).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(locators.Locators.NAME_INPUT)
        )

        driver.find_element(*locators.Locators.NAME_INPUT).send_keys(data.USER_NAME)
        driver.find_element(*locators.Locators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*locators.Locators.PASSWORD_INPUT).send_keys(short_password)
        driver.find_element(*locators.Locators.REGISTER_BUTTON).click()

        error = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(locators.Locators.PASSWORD_ERROR_MESSAGE)
        )
        assert error.is_displayed()