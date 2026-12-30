
import os
import allure
import pytest
from dotenv import load_dotenv
from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.chrome.options import Options

load_dotenv()

BASE_URL = os.getenv("BASE_URL", "https://ldecor.ru")


@pytest.fixture(scope="function")
def driver():
    options = Options()
    if os.getenv("HEADLESS", "true").lower()=="true":
        options.add_argument("--headless-new")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    browser = webdriver.Chrome(options=options)
    browser.set_page_load_timeout(20)

    try:
        browser.get(BASE_URL)
    except TimeoutException:
        browser.quit()
        pytest.fail(f"Сайт {BASE_URL} не загрузился за 20 секунд")

    yield browser
    browser.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when in ("setup", "call") and rep.failed:
        web_driver = item.funcargs.get("driver")
        if web_driver:
            allure.attach(
                web_driver.get_screenshot_as_png(),
                name="Screenshot_on_failure",
                attachment_type=allure.attachment_type.PNG,
            )













