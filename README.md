# Sprint_9

UI-тесты сервиса Foodgram (общий стенд: https://foodgram-frontend-1.foodgram.education-services.ru)

## Стек

- pytest
- Selenium WebDriver (Chrome, headless)
- Allure (отчёты)
- Faker (генерация тестовых данных)
- Page Object Model

## Структура

```
assets/     — файл изображения для загрузки в форму рецепта (assets/recipe_image.png)
data/       — статические константы (data/config.py) и генерация тестовых данных (data/user_data.py, data/recipe_data.py)
locators/   — все локаторы, по одному модулю на страницу
pages/      — Page Object: BasePage, SignInPage, SignUpPage, MainPage, CreateRecipePage, SingleRecipePage
test/       — тесты: test_signin.py (авторизация), test_signup.py (создание аккаунта), test_create_recipe.py (создание рецепта)
conftest.py — только фикстуры и хуки (driver, signin_page, signup_page, registered_user, logged_in_user, recipe_data)
```

## Команды

- Установка зависимостей: `.venv/bin/pip install -r requirements.txt`
- Запуск тестов: `.venv/bin/pytest`
- Отдельный тест: `.venv/bin/pytest test/test_create_recipe.py -o addopts=""`
- Перегенерация отчёта: `allure generate allure-results -o allure-report --clean`
- Просмотр отчёта: `allure serve allure-results`

## Покрытые сценарии

- Создание аккаунта (регистрация → переход на страницу авторизации + форма авторизации)
- Авторизация (вход по имени пользователя → переход на главную страницу + кнопка «Выход»)
- Создание рецепта (форма → ингредиент + тег + фото → карточка рецепта с названием)

## Примечания

- Сервис общий: каждый запуск теста регистрации создаёт реальный аккаунт, каждый запуск теста рецепта — реальный рецепт; всегда используются свежие уникальные данные из Faker.
- Вход в аккаунт выполняется по имени пользователя (username), а не по email.

## Docker / Selenoid / CI

- `Dockerfile` — образ с тестами (`python:3-slim` + `pip install -r requirements.txt`).
- `docker-compose.yml` — поднимает Selenoid (`selenoid` + `selenoid-ui`) и контейнер тестов; тесты выполняются в Selenoid (переменная `SELENOID_HOST`), результаты Allure пишутся в `allure-results/` на хосте.
- Запуск в Docker: `docker compose up --build --exit-code-from test_docker`
- `config.json` — конфигурация браузеров Selenoid (Chrome 128.0).
- `.github/workflows/ci.yml` — GitHub Actions: сборка, запуск тестов в Selenoid, генерация Allure-отчёта и выгрузка артефакта.
