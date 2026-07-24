import allure
import pytest

from data import ORDER_CASES
from pages.main_page import MainPage
from pages.order_page import OrderPage


@allure.feature("Order")
class TestOrder:
    @allure.title("Successful scooter order from {entry_point} button")
    @pytest.mark.parametrize("entry_point, order_data", ORDER_CASES)
    def test_successful_order_flow(self, driver, entry_point, order_data):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        main_page.open()

        if entry_point == "top":
            main_page.click_top_order_button()
        else:
            main_page.click_bottom_order_button()

        order_page.fill_customer_form(order_data)
        order_page.fill_rent_form(order_data)
        order_page.confirm_order()

        assert order_page.is_success_modal_visible()
