"""Page Object для главной страницы (список рецептов)."""

from locators import main_page_locators as locators
from pages.base_page import BasePage
from pages.create_recipe_page import CreateRecipePage


class MainPage(BasePage):
    """Главная страница сайта (/recipes)."""

    HEADER_TITLE = "Рецепты"

    def is_main_page_displayed(self):
        """Проверяет, что отображается главная страница со списком рецептов."""
        return self.get_text(locators.HEADING) == self.HEADER_TITLE

    def is_logout_button_visible(self):
        """Проверяет, что отображается кнопка «Выход» в меню пользователя."""
        return self.is_element_visible(locators.LOGOUT_LINK)

    def go_to_create_recipe(self):
        """Переходит на страницу создания рецепта и возвращает её Page Object."""
        self.click(locators.CREATE_RECIPE_LINK)
        self.wait_for_url_contains("/recipes/create")
        return CreateRecipePage(self.driver)
