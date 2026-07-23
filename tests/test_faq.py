import allure
import pytest

from data import FAQ_ITEMS
from pages.main_page import MainPage


@allure.feature("FAQ")
@allure.title("Text opens for FAQ item #{question_index}")
@pytest.mark.parametrize("question_index, expected_text", FAQ_ITEMS)
def test_faq_answer_opens_after_click(driver, question_index, expected_text):
    main_page = MainPage(driver)
    main_page.open()
    main_page.open_faq_item(question_index)

    assert main_page.get_faq_answer(question_index) == expected_text
