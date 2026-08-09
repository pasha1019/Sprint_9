"""Локаторы элементов страницы авторизации."""

from selenium.webdriver.common.by import By

SIGNUP_LINK = (By.XPATH, "//a[@href='/signup']")
HEADING = (By.TAG_NAME, "h1")
EMAIL_INPUT = (By.NAME, "email")
PASSWORD_INPUT = (By.NAME, "password")
SUBMIT_BUTTON = (By.XPATH, "//form//button[contains(text(), 'Войти')]")
