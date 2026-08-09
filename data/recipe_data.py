"""Генерация тестовых данных для создания рецепта."""

from faker import Faker

from data.config import RECIPE_IMAGE_PATH


def generate_recipe_data():
    """Генерирует уникальные данные нового рецепта для формы его создания."""
    fake = Faker("ru_RU")
    return {
        "name": f"Тестовое блюдо {fake.unique.word()} {fake.random_int(1000, 9999)}",
        "description": fake.sentence(nb_words=8),
        "cooking_time": str(fake.random_int(10, 60)),
        "ingredient_name": "помидоры",
        "ingredient_amount": "2",
        "tag": "Обед",
        "image_path": str(RECIPE_IMAGE_PATH),
    }
