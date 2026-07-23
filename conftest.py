from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options


SYSTEM_FIREFOX_PATH = Path(r"C:\Program Files\Mozilla Firefox\firefox.exe")
PLAYWRIGHT_FIREFOX_PATH = Path.home() / "AppData" / "Local" / "ms-playwright" / "firefox-1511" / "firefox" / "firefox.exe"


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--width=1440")
    options.add_argument("--height=1000")
    if not SYSTEM_FIREFOX_PATH.exists() and PLAYWRIGHT_FIREFOX_PATH.exists():
        options.binary_location = str(PLAYWRIGHT_FIREFOX_PATH)
    browser = webdriver.Firefox(options=options)
    browser.implicitly_wait(0)
    try:
        yield browser
    finally:
        browser.quit()
