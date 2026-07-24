import allure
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
    @allure.step("Open main page")
    def open(self):
        self.open_url(BASE_URL)
        self.accept_cookies_if_visible()

    @allure.step("Open order page")
    def open_order_page(self):
        self.open_url(ORDER_URL)
        self.accept_cookies_if_visible()

    @allure.step("Click top order button")
    def click_top_order_button(self):
        self.click(MainPageLocators.TOP_ORDER_BUTTON)

    @allure.step("Click bottom order button")
    def click_bottom_order_button(self):
        self.scroll_to(MainPageLocators.BOTTOM_ORDER_BUTTON)
        self.click(MainPageLocators.BOTTOM_ORDER_BUTTON)

    @allure.step("Open FAQ item #{index}")
    def open_faq_item(self, index):
        locator = MainPageLocators.faq_question(index)
        self.scroll_to(locator)
        self.click(locator)

    @allure.step("Get FAQ answer #{index}")
    def get_faq_answer(self, index):
        return self.wait_visible(MainPageLocators.faq_answer(index)).text

    @allure.step("Click Scooter logo")
    def click_scooter_logo(self):
        self.click(MainPageLocators.SCOOTER_LOGO)
        self.wait_url_to_be(BASE_URL)

    @allure.step("Click Yandex logo")
    def click_yandex_logo(self):
        self.click(MainPageLocators.YANDEX_LOGO)
