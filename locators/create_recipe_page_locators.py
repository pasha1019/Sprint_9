"""Локаторы элементов формы создания рецепта."""

from selenium.webdriver.common.by import By

NAME_INPUT = (By.XPATH, "//form//label[contains(., 'Название рецепта')]//input")
DESCRIPTION_INPUT = (
    By.XPATH,
    "//form//label[contains(., 'Описание рецепта')]//textarea",
)
COOKING_TIME_INPUT = (
    By.XPATH,
    "//form//label[contains(., 'Время приготовления')]//input",
)
INGREDIENT_NAME_INPUT = (By.XPATH, "//form//label[contains(., 'Ингредиенты')]//input")
INGREDIENT_AMOUNT_INPUT = (
    By.XPATH,
    "//form//input[contains(@class, 'ingredientsAmountValue')]",
)
ADD_INGREDIENT_BUTTON = (By.XPATH, "//form//div[contains(@class, 'ingredientAdd')]")
IMAGE_INPUT = (By.XPATH, "//form//input[@type='file']")
SUBMIT_BUTTON = (By.XPATH, "//form//button[contains(text(), 'Создать рецепт')]")


def tag_button(tag_name):
    """Возвращает локатор кнопки выбора тега по названию тега."""
    return (By.XPATH, f"//div[span[text()='{tag_name}']]//button")


def ingredient_suggestion(name):
    """Возвращает локатор подсказки ингредиента по его названию."""
    return (By.XPATH, f"//div[text()='{name}']")
