from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from urls import BASE_URL, ORDER_URL


class MainPageLocators:
    TOP_ORDER_BUTTON = (By.XPATH, ".//div[contains(@class, 'Header_Nav')]//button[text()='Заказать']")
    BOTTOM_ORDER_BUTTON = (By.XPATH, ".//div[contains(@class, 'Home_FinishButton')]//button[text()='Заказать']")
    SCOOTER_LOGO = (By.XPATH, ".//a[contains(@class, 'Header_LogoScooter')]")
    YANDEX_LOGO = (By.XPATH, ".//a[contains(@class, 'Header_LogoYandex')]")

    @staticmethod
    def faq_question(index):
        return (By.ID, f"accordion__heading-{index}")

    @staticmethod
    def faq_answer(index):
        return (By.ID, f"accordion__panel-{index}")


class MainPage(BasePage):
    def open(self):
        self.driver.get(BASE_URL)
        self.accept_cookies_if_visible()

    def open_order_page(self):
        self.driver.get(ORDER_URL)
        self.accept_cookies_if_visible()

    def click_top_order_button(self):
        self.click(MainPageLocators.TOP_ORDER_BUTTON)

    def click_bottom_order_button(self):
        self.scroll_to(MainPageLocators.BOTTOM_ORDER_BUTTON)
        self.click(MainPageLocators.BOTTOM_ORDER_BUTTON)

    def open_faq_item(self, index):
        locator = MainPageLocators.faq_question(index)
        self.scroll_to(locator)
        self.click(locator)

    def get_faq_answer(self, index):
        return self.wait_visible(MainPageLocators.faq_answer(index)).text

    def click_scooter_logo(self):
        self.click(MainPageLocators.SCOOTER_LOGO)
        self.wait.until(lambda driver: driver.current_url == BASE_URL)

    def click_yandex_logo(self):
        self.click(MainPageLocators.YANDEX_LOGO)
