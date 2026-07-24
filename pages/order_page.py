import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from pages.base_page import BasePage


class OrderPageLocators:
    FIRST_NAME_INPUT = (By.XPATH, ".//input[@placeholder='* Имя']")
    LAST_NAME_INPUT = (By.XPATH, ".//input[@placeholder='* Фамилия']")
    ADDRESS_INPUT = (By.XPATH, ".//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO_INPUT = (By.XPATH, ".//input[@placeholder='* Станция метро']")
    PHONE_INPUT = (By.XPATH, ".//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, ".//button[text()='Далее']")

    DELIVERY_DATE_INPUT = (By.XPATH, ".//input[@placeholder='* Когда привезти самокат']")
    RENT_PERIOD_DROPDOWN = (By.XPATH, ".//div[text()='* Срок аренды']")
    COMMENT_INPUT = (By.XPATH, ".//input[@placeholder='Комментарий для курьера']")
    ORDER_BUTTON = (By.XPATH, ".//div[contains(@class, 'Order_Buttons')]//button[text()='Заказать']")
    CONFIRM_ORDER_BUTTON = (By.XPATH, ".//button[text()='Да']")
    SUCCESS_MODAL = (By.XPATH, ".//div[contains(@class, 'Order_ModalHeader') and contains(text(), 'Заказ оформлен')]")

    @staticmethod
    def metro_station(name):
        return (By.XPATH, f".//div[contains(@class, 'select-search__select')]//button[.//div[text()='{name}']]")

    @staticmethod
    def rent_period(period):
        return (By.XPATH, f".//div[contains(@class, 'Dropdown-option') and text()='{period}']")

    @staticmethod
    def scooter_color(color):
        return (By.ID, color)


class OrderPage(BasePage):
    @allure.step("Fill customer form")
    def fill_customer_form(self, data):
        self.set_text(OrderPageLocators.FIRST_NAME_INPUT, data["first_name"])
        self.set_text(OrderPageLocators.LAST_NAME_INPUT, data["last_name"])
        self.set_text(OrderPageLocators.ADDRESS_INPUT, data["address"])
        self.set_text(OrderPageLocators.METRO_INPUT, data["metro"])
        self.click(OrderPageLocators.metro_station(data["metro"]))
        self.set_text(OrderPageLocators.PHONE_INPUT, data["phone"])
        self.click(OrderPageLocators.NEXT_BUTTON)

    @allure.step("Fill rent form")
    def fill_rent_form(self, data):
        self.set_text(OrderPageLocators.DELIVERY_DATE_INPUT, data["date"])
        self.wait_visible(OrderPageLocators.DELIVERY_DATE_INPUT).send_keys(Keys.ENTER)
        self.click(OrderPageLocators.RENT_PERIOD_DROPDOWN)
        self.click(OrderPageLocators.rent_period(data["rent_period"]))
        self.click(OrderPageLocators.scooter_color(data["color"]))
        self.set_text(OrderPageLocators.COMMENT_INPUT, data["comment"])

    @allure.step("Confirm order")
    def confirm_order(self):
        self.click(OrderPageLocators.ORDER_BUTTON)
        self.click(OrderPageLocators.CONFIRM_ORDER_BUTTON)

    @allure.step("Check success modal is visible")
    def is_success_modal_visible(self):
        return self.wait_visible(OrderPageLocators.SUCCESS_MODAL).is_displayed()
