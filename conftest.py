import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--width=1440")
    options.add_argument("--height=1000")
    browser = webdriver.Firefox(options=options)
    try:
        yield browser
    finally:
        browser.quit()
