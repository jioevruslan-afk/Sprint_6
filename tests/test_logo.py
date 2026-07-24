import allure

from pages.main_page import MainPage
from urls import BASE_URL, DZEN_URL_PART


@allure.feature("Navigation")
class TestLogo:
    @allure.title("Scooter logo opens main page")
    def test_scooter_logo_opens_main_page(self, driver):
        main_page = MainPage(driver)
        main_page.open_order_page()
        main_page.click_scooter_logo()

        assert main_page.get_current_url() == BASE_URL

    @allure.title("Yandex logo opens Dzen in a new tab")
    def test_yandex_logo_opens_dzen_in_new_tab(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.click_yandex_logo()
        main_page.switch_to_new_window()

        assert main_page.wait_url_contains(DZEN_URL_PART)
