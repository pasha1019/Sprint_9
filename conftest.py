"""Фикстуры и хуки pytest для UI-тестов."""

import os

import allure
import pytest
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

from data.config import API_URL
from data.user_data import generate_user_data
from pages.signin_page import SignInPage


def pytest_addoption(parser):
    """Добавляет опцию запуска Chrome в headless-режиме."""
    parser.addoption(
        "--headless",
        action="store_true",
        default=True,
        help="Run Chrome in headless mode",
    )


@pytest.fixture
def driver(request):
    """Предусловие: запускает браузер и закрывает его после теста.

    Если задана переменная окружения SELENOID_HOST (например, в
    docker-compose), тесты выполняются в Selenoid через Remote WebDriver,
    иначе — в локальном Chrome в headless-режиме.
    """
    options = Options()
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--lang=ru")
    selenoid_host = os.getenv("SELENOID_HOST")
    if selenoid_host:
        options.set_capability("browserName", "chrome")
        options.set_capability("browserVersion", "128.0")
        options.set_capability("selenoid:options", {"enableVideo": False})
        driver = webdriver.Remote(
            command_executor=f"http://{selenoid_host}:4444/wd/hub",
            options=options,
        )
    else:
        if request.config.getoption("--headless"):
            options.add_argument("--headless=new")
        driver = webdriver.Chrome(service=Service(), options=options)
    driver.set_page_load_timeout(30)
    yield driver
    driver.quit()


@pytest.fixture
def signin_page(driver):
    """Предусловие: открывает страницу авторизации и возвращает её Page Object."""
    page = SignInPage(driver)
    page.open("/signin")
    return page


@pytest.fixture
def signup_page(signin_page):
    """Предусловие: переходит на страницу регистрации и возвращает её Page Object."""
    return signin_page.click_signup_link()


@pytest.fixture
def registered_user():
    """Предусловие: создаёт нового пользователя через API и возвращает его данные."""
    user_data = generate_user_data()
    response = requests.post(f"{API_URL}/api/users/", json=user_data)
    if response.status_code >= 400:
        raise RuntimeError(
            f"Не удалось создать пользователя: {response.status_code} {response.text}"
        )
    return user_data


@pytest.fixture
def logged_in_user(signin_page, registered_user):
    """Предусловие: выполняет вход под созданным пользователем и возвращает главную страницу."""
    signin_page.fill_login_form(registered_user)
    return signin_page.submit_login_form()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Постусловие: прикрепляет скриншот и URL в Allure при падении теста."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver is not None:
            allure.attach(
                driver.get_screenshot_as_png(),
                name="screenshot_on_failure",
                attachment_type=allure.attachment_type.PNG,
            )
            allure.attach(
                driver.current_url,
                name="page_url_on_failure",
                attachment_type=allure.attachment_type.TEXT,
            )
