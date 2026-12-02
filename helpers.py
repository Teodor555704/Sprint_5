# Общие шаги для тестов: регистрация нового пользователя, вход и выход из аккаунта
import time

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

import data
import locators
import generator


# Регистрирует нового пользователя со сгенерированными данными
# и сразу выполняет вход. Возвращает кортеж (email, password),
# чтобы тест мог потом войти в аккаунт повторно, если понадобится
def register_new_user(driver):
    email = generator.generate_email()
    password = generator.generate_password()

    driver.get(data.BASE_URL + "login")
    driver.find_element(*locators.Locators.REGISTER_LINK).click()

    WebDriverWait(driver, 15).until(
        expected_conditions.visibility_of_element_located(locators.Locators.NAME_INPUT)
    )

    driver.find_element(*locators.Locators.NAME_INPUT).send_keys(data.USER_NAME)
    driver.find_element(*locators.Locators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*locators.Locators.PASSWORD_INPUT).send_keys(password)

    # На стенде регистрация иногда обрабатывается медленно,
    # поэтому пробуем нажать кнопку до трёх раз, пока страница
    # не покинет форму регистрации
    for _ in range(3):
        driver.find_element(*locators.Locators.REGISTER_BUTTON).click()
        try:
            WebDriverWait(driver, 15).until_not(
                expected_conditions.url_contains("/register")
            )
            break
        except TimeoutException:
            continue

    # Сайт не логинит автоматически — входим сами, тем же пользователем
    login(driver, email, password)
    return email, password


# Выполняет вход: заполняет форму и нажимает «Войти»
def login(driver, email, password):
    driver.get(data.BASE_URL + "login")

    WebDriverWait(driver, 15).until(
        expected_conditions.visibility_of_element_located(locators.Locators.EMAIL_INPUT)
    )

    driver.find_element(*locators.Locators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*locators.Locators.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*locators.Locators.SUBMIT_LOGIN_BUTTON).click()

    # После входа возвращаемся на главную
    WebDriverWait(driver, 15).until(
        expected_conditions.visibility_of_element_located(
            locators.Locators.MAKE_ORDER_BUTTON
        )
    )


# Выполняет выход: через личный кабинет и кнопку «Выйти»
def logout(driver):
    WebDriverWait(driver, 15).until(
        expected_conditions.element_to_be_clickable(
            locators.Locators.PERSONAL_ACCOUNT_BUTTON
        )
    ).click()

    # Дожидаемся загрузки профиля — только там есть кнопка «Выйти»
    WebDriverWait(driver, 15).until(
        expected_conditions.element_to_be_clickable(locators.Locators.LOGOUT_BUTTON)
    ).click()

    # После выхода возвращаемся на страницу входа
    WebDriverWait(driver, 15).until(
        expected_conditions.url_contains("/login")
    )