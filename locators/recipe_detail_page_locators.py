"""Локаторы элементов страницы одного рецепта."""

from selenium.webdriver.common.by import By

RECIPE_TITLE = (By.XPATH, "//h1[contains(@class, 'single-card__title')]")
