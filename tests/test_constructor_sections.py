# Переходы между разделами конструктора: «Булки», «Соусы», «Начинки»
import time

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import data
import locators
import helpers


def _check_tab_switch(driver, tab_locator):
    # Кликаем по вкладке и проверяем, что именно она стала активной
    tab = WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable(tab_locator)
    )
    # Обычный клик перехватывается перекрывающим слоем шапки,
    # поэтому кликаем напрямую через JavaScript
    driver.execute_script("arguments[0].click();", tab)
    time.sleep(1)

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(locators.Locators.ACTIVE_TAB)
    )
    active_tab_text = driver.find_element(*locators.Locators.ACTIVE_TAB).text
    assert tab.text in active_tab_text


def test_switch_to_buns_section(driver):
    helpers.register_new_user(driver)
    _check_tab_switch(driver, locators.Locators.TAB_BUNS)


def test_switch_to_sauces_section(driver):
    helpers.register_new_user(driver)
    _check_tab_switch(driver, locators.Locators.TAB_SAUCES)


def test_switch_to_fillings_section(driver):
    helpers.register_new_user(driver)
    _check_tab_switch(driver, locators.Locators.TAB_FILLINGS)