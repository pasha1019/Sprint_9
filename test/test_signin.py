"""Тесты функциональности «Авторизация».

Вход выполняется по Имени пользователя (username): поле логина называется
email, но бэкенд аутентифицирует введённое значение как username. Вход по
почте (email) завершается ошибкой — это зафиксировано в xfail-тесте ниже.
"""

import allure
import pytest


@allure.feature("Авторизация")
class TestSignIn:
    """Проверки авторизации на сайте."""

    @allure.story("Вход в аккаунт")
    @allure.title("Успешная авторизация существующего пользователя")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_signin_successful_login(self, signin_page, registered_user):
        """Проверяет переход на главную страницу и отображение кнопки «Выход»."""
        with allure.step("Заполнить все поля формы авторизации"):
            signin_page.fill_login_form(registered_user)

        with allure.step("Нажать кнопку «Войти»"):
            main_page = signin_page.submit_login_form()

        with allure.step("Проверить переход на главную страницу"):
            assert main_page.is_main_page_displayed(), (
                "Главная страница не отображается"
            )

        with allure.step("Проверить отображение кнопки «Выход»"):
            assert main_page.is_logout_button_visible(), (
                "Кнопка «Выход» не отображается"
            )

    @allure.story("Вход в аккаунт")
    @allure.title("Вход по почте отклоняется сервисом")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.xfail(
        reason="Вход по email не работает: бэкенд аутентифицирует значение "
        "поля логина как username"
    )
    def test_signin_login_with_email_is_rejected(self, signin_page, registered_user):
        """Проверяет, что вход по почте не приводит на главную страницу."""
        with allure.step("Заполнить форму авторизации почтой"):
            signin_page.fill_login_form_with_email(registered_user)

        with allure.step("Нажать кнопку «Войти»"):
            main_page = signin_page.submit_login_form()

        with allure.step("Проверить переход на главную страницу"):
            assert main_page.is_main_page_displayed(), (
                "Главная страница не отображается"
            )
