import pytest
import allure
from selenium.webdriver.common.by import By

@pytest.mark.smoke
@allure.feature("Smoke")
@allure.title("Open main page")
def test_open_main_page(driver):
    """Test that main page opens correctly"""
    with allure.step("Check URL contains 'ldecor'"):
        assert "ldecor" in driver.current_url.lower(), f"URL doesn't contain 'ldecor': {driver.current_url}"
    
    with allure.step("Check page title is not empty"):
        assert driver.title != "", "Page title is empty"

@pytest.mark.smoke
@allure.feature("Smoke")
@allure.title("Check page body")
def test_page_has_body(driver):
    """Test that page has body with content"""
    with allure.step("Find body element"):
        body = driver.find_element(By.TAG_NAME, "body")
        assert body is not None, "Body element not found"
    
    with allure.step("Check body text is not empty"):
        assert body.text.strip() != "", "Body text is empty"