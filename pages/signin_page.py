"""Page Object для страницы авторизации."""

from locators import signin_page_locators as locators
from pages.base_page import BasePage
from pages.main_page import MainPage
from pages.signup_page import SignUpPage


class SignInPage(BasePage):
    """Страница авторизации (/signin)."""

    HEADER_TITLE = "Войти на сайт"

    def click_signup_link(self):
        """Переходит на страницу регистрации и возвращает её Page Object."""
        self.click(locators.SIGNUP_LINK)
        self.wait_for_url_contains("/signup")
        return SignUpPage(self.driver)

    def fill_login_form(self, user_data):
        """Заполняет поля логина и пароль формы авторизации.

        Поле логина называется email, но бэкенд аутентифицирует введённое
        значение как имя пользователя (username), поэтому подставляем username,
        а не email — иначе вход не работает.
        """
        self.fill(locators.EMAIL_INPUT, user_data["username"])
        self.fill(locators.PASSWORD_INPUT, user_data["password"])

    def fill_login_form_with_email(self, user_data):
        """Заполняет форму авторизации почтой вместо имени пользователя.

        Используется только в xfail-тесте: бэкенд аутентифицирует значение
        поля логина как username, поэтому вход по email завершается ошибкой
        (alert «Невозможно войти…»).
        """
        self.fill(locators.EMAIL_INPUT, user_data["email"])
        self.fill(locators.PASSWORD_INPUT, user_data["password"])

    def submit_login_form(self):
        """Отправляет форму авторизации и возвращает главную страницу."""
        self.click(locators.SUBMIT_BUTTON)
        self.wait_for_url_contains("/recipes")
        return MainPage(self.driver)

    def is_signin_form_visible(self):
        """Проверяет, что отображается форма авторизации."""
        return (
            self.is_element_visible(locators.EMAIL_INPUT)
            and self.is_element_visible(locators.PASSWORD_INPUT)
            and self.is_element_visible(locators.SUBMIT_BUTTON)
            and self.get_text(locators.HEADING) == self.HEADER_TITLE
        )
