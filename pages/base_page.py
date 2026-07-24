import allure
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    @allure.step("Open page: {url}")
    def open_url(self, url):
        self.driver.get(url)

    @allure.step("Get current URL")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Wait until current URL is {url}")
    def wait_url_to_be(self, url):
        return self.wait.until(EC.url_to_be(url))

    @allure.step("Wait until current URL contains {url_part}")
    def wait_url_contains(self, url_part):
        return self.wait.until(EC.url_contains(url_part))

    @allure.step("Wait until element is visible")
    def wait_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step("Wait until element is clickable")
    def wait_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    @allure.step("Click element")
    def click(self, locator):
        self.wait_clickable(locator).click()

    @allure.step("Set text: {value}")
    def set_text(self, locator, value):
        element = self.wait_visible(locator)
        element.clear()
        element.send_keys(value)

    @allure.step("Scroll to element")
    def scroll_to(self, locator):
        element = self.wait_visible(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        return element

    @allure.step("Switch to new browser window")
    def switch_to_new_window(self):
        self.wait.until(lambda driver: len(driver.window_handles) > 1)
        self.driver.switch_to.window(self.driver.window_handles[-1])
        return self.wait.until(lambda driver: driver.current_url != "about:blank")

    @allure.step("Accept cookies if banner is visible")
    def accept_cookies_if_visible(self):
        try:
            self.wait_clickable(("id", "rcc-confirm-button")).click()
        except TimeoutException:
            pass
