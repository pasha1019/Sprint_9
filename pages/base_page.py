"""Базовый класс Page Object с общими методами работы со страницей."""

from selenium.common.exceptions import WebDriverException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from data.config import BASE_URL


class BasePage:
    """Общие методы для всех страниц сайта."""

    def __init__(self, driver):
        """Сохраняет драйвер и настраивает явное ожидание по умолчанию."""
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open(self, path=""):
        """Открывает страницу по относительному пути от базового URL."""
        self.driver.get(f"{BASE_URL}{path}")

    def find(self, locator):
        """Возвращает видимый элемент по локатору."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        """Кликает по кликабельному элементу."""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def fill(self, locator, text):
        """Очищает поле и вводит в него текст."""
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def get_current_url(self):
        """Возвращает текущий URL страницы."""
        return self.driver.current_url

    def wait_for_url_contains(self, text, timeout=15):
        """Ожидает появления фрагмента текста в URL."""
        return WebDriverWait(self.driver, timeout).until(EC.url_contains(text))

    def get_text(self, locator):
        """Возвращает текст элемента."""
        return self.find(locator).text

    def is_element_visible(self, locator):
        """Проверяет, отображается ли элемент на странице."""
        try:
            self.find(locator)
            return True
        except WebDriverException:
            return False
