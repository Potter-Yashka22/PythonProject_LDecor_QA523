import pytest
import allure
from src.sel import *
from selenium.webdriver.common.by import By
from pages.main_page import MainPage


@pytest.mark.unit
@allure.feature("Главная страница и навигация")
@allure.title("Проверка навигации и поиска на главной странице")
def test_main_page_navigation_and_search(driver):
    main_page = MainPage(driver)
    
    # Открываем главную страницу
    main_page.open_main()
    
    with allure.step("Проверка начального состояния корзины"):
        assert main_page.get_basket_count() == 0, "Начальный счетчик корзины должен быть равен 0"
    
    with allure.step("Переход в раздел 'Акции'"):
        main_page.go_to_special()
        assert "/special/" in driver.current_url, "URL должен содержать /special/"
        h1_text = main_page.get_h1_text()
        assert "СПЕЦИАЛЬНЫЕ ПРЕДЛОЖЕНИЯ" in h1_text, f"В заголовке H1 должно быть 'СПЕЦИАЛЬНЫЕ ПРЕДЛОЖЕНИЯ', найдено: {h1_text}"
    
    with allure.step("Возврат на главную страницу через логотип"):
        main_page.click_logo()
        assert driver.current_url == MainPage.URL, f"URL должен быть {MainPage.URL}"
        h1_text = main_page.get_h1_text()
        assert h1_text != "", "Заголовок H1 не должен быть пустым"
    
    with allure.step("Поиск товара 'плитка'"):
        main_page.search_product("плитка")
        assert "/search/" in driver.current_url, "URL должен содержать /search/"
        h1_text = main_page.get_h1_text()
        assert "Поиск" in h1_text, f"В заголовке H1 должно быть 'Поиск', найдено: {h1_text}"
