
import pytest
from src.sel import *
import allure
from pages.main_page import MainPage

@allure.feature("Шапка сайта и контакты")
@allure.title("Открытие модального окна по клику на 'Обратный звонок' в шапке")
def test_open_callback_form(driver):
    main_page = MainPage(driver)
    main_page.click_callback_button()
    warning_text = main_page.get_callback_warning_text()
    assert "Форма не актуальна" in warning_text, (
        f"Ожидалось сообщение 'Форма не актуальна', но получено: '{warning_text}'"
    )

@pytest.mark.xfail(reason="Баг: в шапке отображается +7 495 127-71-06, а в href указан tel:+74991105468")
@allure.feature("Шапка сайта и контакты")
@allure.title("Соответствие отображаемого телефона и ссылки tel: в шапке")
def test_header_phone_matches_href(driver):
    main_page = MainPage(driver)
    visible_text, href = main_page.get_header_phone_info()

    visible_digits = "".join(filter(str.isdigit, visible_text))
    href_digits = "".join(filter(str.isdigit, href))

    assert visible_digits == href_digits, (
        f"Номер на экране ({visible_text}) не совпадает со ссылкой ({href})"
    )



















