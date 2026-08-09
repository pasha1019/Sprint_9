"""Генерация тестовых данных для регистрации пользователя."""

from faker import Faker

from data.config import PASSWORD


def generate_user_data():
    """Генерирует уникальные данные нового пользователя для формы регистрации."""
    fake = Faker("ru_RU")
    return {
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "username": f"{fake.user_name()}_{fake.random_int(1000, 9999)}",
        "email": fake.email(),
        "password": PASSWORD,
    }
