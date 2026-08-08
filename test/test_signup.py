"""Тесты функциональности «Создание аккаунта»."""

import allure

from data.user_data import generate_user_data


@allure.feature("Регистрация")
class TestSignUp:
    """Проверки регистрации нового аккаунта."""

    @allure.story("Создание аккаунта")
    @allure.title("Успешная регистрация нового пользователя")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_signup_successful_registration(self, signin_page, signup_page):
        """Проверяет переход на страницу авторизации и отображение формы авторизации."""
        with allure.step("Заполнить все поля формы регистрации"):
            user_data = generate_user_data()
            signup_page.fill_registration_form(user_data)

        with allure.step("Нажать кнопку «Создать аккаунт»"):
            signup_page.submit_form()

        with allure.step("Проверить переход на страницу авторизации"):
            assert signin_page.wait_for_url_contains("/signin"), (
                "Нет перехода на страницу авторизации"
            )

        with allure.step("Проверить отображение формы авторизации"):
            assert signin_page.is_signin_form_visible(), (
                "Форма авторизации не отображается"
            )

    @allure.story("Создание аккаунта")
    @allure.title("Переход со страницы авторизации на форму регистрации")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_signup_navigation_from_signin(self, signin_page):
        """Проверяет переход по кнопке «Создать аккаунт» на форму регистрации."""
        with allure.step("Нажать кнопку «Создать аккаунт»"):
            signup_page = signin_page.click_signup_link()

        with allure.step("Проверить переход на страницу регистрации"):
            assert "/signup" in signup_page.get_current_url()
            assert signup_page.is_registration_page_displayed(), (
                "Страница регистрации не отображается"
            )
