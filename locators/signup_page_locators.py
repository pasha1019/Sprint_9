"""Локаторы элементов страницы регистрации."""

from selenium.webdriver.common.by import By

HEADING = (By.TAG_NAME, "h1")
FIRST_NAME_INPUT = (By.NAME, "first_name")
LAST_NAME_INPUT = (By.NAME, "last_name")
USERNAME_INPUT = (By.NAME, "username")
EMAIL_INPUT = (By.NAME, "email")
PASSWORD_INPUT = (By.NAME, "password")
SUBMIT_BUTTON = (By.XPATH, "//form//button[contains(text(), 'Создать аккаунт')]")
