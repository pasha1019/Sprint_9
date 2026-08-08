"""Page Object для страницы одного рецепта."""

from locators import recipe_detail_page_locators as locators
from pages.base_page import BasePage


class SingleRecipePage(BasePage):
    """Страница рецепта (/recipes/{id})."""

    def wait_for_loaded(self):
        """Ожидает отображения названия рецепта на странице."""
        return self.find(locators.RECIPE_TITLE)

    def get_recipe_title(self):
        """Возвращает название рецепта из заголовка карточки."""
        return self.get_text(locators.RECIPE_TITLE)
