"""Тесты функциональности «Создание рецепта»."""

import allure

from data.recipe_data import generate_recipe_data


@allure.feature("Рецепты")
class TestCreateRecipe:
    """Проверки создания рецепта."""

    @allure.story("Создание рецепта")
    @allure.title("Создание рецепта с ингредиентом, тегом и фотографией")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_create_recipe(self, logged_in_user):
        """Проверяет, что после создания на карточке рецепта отображается его название."""
        recipe_data = generate_recipe_data()

        with allure.step("Перейти на страницу создания рецепта"):
            create_recipe_page = logged_in_user.go_to_create_recipe()

        with allure.step("Заполнить название, описание и время приготовления"):
            create_recipe_page.fill_name(recipe_data["name"])
            create_recipe_page.fill_description(recipe_data["description"])
            create_recipe_page.fill_cooking_time(recipe_data["cooking_time"])

        with allure.step("Выбрать тег рецепта"):
            create_recipe_page.select_tag(recipe_data["tag"])

        with allure.step("Добавить ингредиент"):
            create_recipe_page.add_ingredient(
                recipe_data["ingredient_name"], recipe_data["ingredient_amount"]
            )

        with allure.step("Загрузить фотографию рецепта"):
            create_recipe_page.upload_image(recipe_data["image_path"])

        with allure.step("Отправить форму создания рецепта"):
            recipe_page = create_recipe_page.submit()

        with allure.step("Проверить название на карточке созданного рецепта"):
            assert recipe_page.get_recipe_title() == recipe_data["name"], (
                "Название на карточке рецепта не совпадает с введённым"
            )
