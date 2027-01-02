import allure
from pages.base_page import *
from selenium.webdriver.common.by import By



class MainPage(BasePage):
    URL="https://ldecor.ru/"
    Logo_Link=(By.CSS_SELECTOR, ".header-bottom .logo a")
    Search_Input=(By.CSS_SELECTOR, "form[action='/search/'] input[name='q']")
    Search_Button=(By.CSS_SELECTOR, "form[action='/search/'] button")
    Basket_Link=(By.CSS_SELECTOR, ".header-top a[href='/basket/']")
    Basket_Counter=(By.CSS_SELECTOR, ".header-top a[href='/basket/'] .bx-opener")
    Phone_Link=(By.CSS_SELECTOR, ".header-bottom a.header-phone")

    Special_Menu_Link=(By.PARTIAL_LINK_TEXT, "АКЦИИ")
    Catalog_Menu_Link=(By.CSS_SELECTOR, ".header_catalog_wrapper a[href='/catalog/']")
    Header_Menu_Links=(By.CSS_SELECTOR, ".header_catalog .menu_flex_link a")
    Callback_Button = (By.CSS_SELECTOR, ".header-bottom a.b24-web-form-popup-btn-15")
    Callback_Warning_Text = (By.CSS_SELECTOR, ".b24-form-state.b24-form-warning .b24-form-state-text")
    PAGE_H1 = (By.TAG_NAME, "h1")

    @allure.step("Получить заголовок H1 страницы")
    def get_h1_text(self) -> str:
        return self.get_text(self.PAGE_H1)

    @allure.step("Открыть главную страницу LDecor")
    def open_main(self):
        self.open(self.URL)

    @allure.step("Кликнуть по логотипа Ldecor")
    def click_logo(self):
        self.click(self.Logo_Link)

    @allure.step("Выполнить поиск по запросу: '{query}'")
    def search_product(self, query: str, press_enter: bool=False):
        self.send_keys(self.Search_Input, query, press_enter=press_enter)
        if not press_enter:
            self.click(self.Search_Button)

    @allure.step("Перейти в корзину из шапки")
    def go_to_basket(self):
        self.click(self.Basket_Link)

    @allure.step("Получить кол-во товаров в счётчике корзины")
    def get_basket_count(self)->int:
        text=self.get_text(self.Basket_Counter)
        return int(text) if text.isdigit() else 0

    @allure.step("Перейти в раздел 'Акции'")
    def go_to_special(self):
        self.click(self.Special_Menu_Link)

    @allure.step("Перейти в раздел 'Каталог'")
    def go_to_catalog(self):
        self.click(self.Catalog_Menu_Link)

    @allure.step("Получить данные телефона в шапке (текст и href)")
    def get_header_phone_info(self)-> tuple[str, str]:
        element=self.find(self.Phone_Link)
        return element.text.strip(), element.get_attribute("href")

    @allure.step("Нажать на кнопку 'Обратный звонок' в шапке")
    def click_callback_button(self):
        self.click(self.Callback_Button)

    @allure.step("Проверить, что окно формы обратного звонка открылось")
    def is_callback_modal_visible(self) -> bool:
        return self.find(self.Callback_Warning_Text).is_displayed()

    @allure.step("Получить текст предупреждения в окне обратного звонка")
    def get_callback_warning_text(self) -> str:
        return self.get_text(self.Callback_Warning_Text)