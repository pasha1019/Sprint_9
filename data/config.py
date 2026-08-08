"""Статические константы, используемые в тестах."""

from pathlib import Path

BASE_URL = "https://foodgram-frontend-1.foodgram.education-services.ru"
API_URL = "https://foodgram-backend-1.foodgram.education-services.ru"
PASSWORD = "TestPass_123"
RECIPE_IMAGE_PATH = (
    Path(__file__).resolve().parent.parent / "assets" / "recipe_image.png"
)
