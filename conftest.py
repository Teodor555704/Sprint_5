# Фикстура с браузером: каждый тест получает свой драйвер,
# который гарантированно закрывается после теста (driver.quit())
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

import data


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(options=options)
    driver.get(data.BASE_URL)
    yield driver
    driver.quit()