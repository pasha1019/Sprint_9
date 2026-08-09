"""Page Object для страницы регистрации."""

from locators import signup_page_locators as locators
from pages.base_page import BasePage


class SignUpPage(BasePage):
    """Страница регистрации (/signup)."""

    HEADER_TITLE = "Регистрация"

    def fill_registration_form(self, user_data):
        """Заполняет все поля формы регистрации данными пользователя."""
        self.fill(locators.FIRST_NAME_INPUT, user_data["first_name"])
        self.fill(locators.LAST_NAME_INPUT, user_data["last_name"])
        self.fill(locators.USERNAME_INPUT, user_data["username"])
        self.fill(locators.EMAIL_INPUT, user_data["email"])
        self.fill(locators.PASSWORD_INPUT, user_data["password"])

    def submit_form(self):
        """Отправляет заполненную форму регистрации."""
        self.click(locators.SUBMIT_BUTTON)

    def is_registration_page_displayed(self):
        """Проверяет, что отображается страница регистрации."""
        return self.get_text(locators.HEADING) == self.HEADER_TITLE
