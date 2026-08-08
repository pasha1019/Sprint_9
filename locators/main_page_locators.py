"""Локаторы элементов главной страницы (список рецептов)."""

from selenium.webdriver.common.by import By

HEADING = (By.TAG_NAME, "h1")
LOGOUT_LINK = (By.XPATH, "//a[text()='Выход']")
CREATE_RECIPE_LINK = (By.XPATH, "//a[text()='Создать рецепт']")
