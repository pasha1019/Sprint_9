"""Page Object для страницы создания рецепта."""

from selenium.webdriver.support import expected_conditions as EC

from locators import create_recipe_page_locators as locators
from pages.base_page import BasePage
from pages.recipe_detail_page import SingleRecipePage


class CreateRecipePage(BasePage):
    """Страница создания рецепта (/recipes/create)."""

    def fill_name(self, name):
        """Заполняет поле «Название рецепта»."""
        self.fill(locators.NAME_INPUT, name)

    def fill_description(self, description):
        """Заполняет поле «Описание рецепта»."""
        self.fill(locators.DESCRIPTION_INPUT, description)

    def fill_cooking_time(self, minutes):
        """Заполняет поле «Время приготовления» в минутах."""
        self.fill(locators.COOKING_TIME_INPUT, minutes)

    def select_tag(self, tag_name):
        """Выбирает тег рецепта кликом по его кнопке."""
        self.click(locators.tag_button(tag_name))

    def select_ingredient_suggestion(self, name):
        """Выбирает подсказку ингредиента из выпадающего списка."""
        self.click(locators.ingredient_suggestion(name))

    def fill_ingredient_amount(self, amount):
        """Заполняет поле количества ингредиента."""
        self.fill(locators.INGREDIENT_AMOUNT_INPUT, amount)

    def add_ingredient(self, name, amount):
        """Добавляет ингредиент: вводит название, выбирает подсказку и указывает количество."""
        self.fill(locators.INGREDIENT_NAME_INPUT, name)
        self.select_ingredient_suggestion(name)
        self.fill_ingredient_amount(amount)
        self.click(locators.ADD_INGREDIENT_BUTTON)

    def upload_image(self, path):
        """Загружает изображение рецепта через скрытый input типа file."""
        element = self.wait.until(EC.presence_of_element_located(locators.IMAGE_INPUT))
        element.send_keys(path)

    def submit(self):
        """Отправляет форму создания рецепта и возвращает страницу рецепта."""
        self.click(locators.SUBMIT_BUTTON)
        recipe_page = SingleRecipePage(self.driver)
        recipe_page.wait_for_loaded()
        return recipe_page
