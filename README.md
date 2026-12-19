# Интернет-магазин на Django (Уроки 22–23)

## Цель
Создать базовую структуру проекта интернет-магазина на Django с использованием GitFlow, подключить PostgreSQL, описать модели каталога, настроить админку, фикстуры и кастомную команду загрузки тестовых данных.

## Структура проекта
- `config/` — основной конфигурационный проект Django.
- `catalog/` — приложение каталога (главная, контакты, модели `Category` и `Product`).
- `catalog/fixtures/` — фикстуры с тестовыми данными.
- `catalog/management/commands/` — кастомные команды (`load_test_data`).
- `screenshots/` — скриншоты работы в Django shell.
- `templates/` — HTML-шаблоны.
- `requirements.txt` — зависимости проекта.
- `.env.example` — шаблон переменных окружения для подключения к БД.

## Что реализовано
- Подключение PostgreSQL через переменные окружения (`.env`).
- Модели `Category` и `Product` со связью `ForeignKey`, полями дат `created_at` / `updated_at`.
- Работа с изображениями товаров (`Pillow`, `MEDIA_URL`, `MEDIA_ROOT`).
- Настройка админки: списки, фильтр по категории, поиск по `name` и `description`.
- Заполнение БД через Django shell (ORM-запросы `create`, `filter`, обновление цены, удаление).
- Фикстуры для категорий и продуктов (`catalog/fixtures/initial_data.json`).
- Кастомная команда `load_test_data`, которая очищает старые данные и загружает фикстуру.

## Стек
- Python
- Django
- PostgreSQL
- `psycopg2-binary`
- `python-dotenv`
- `Pillow`
- `ipython`
- `flake8`

## Как запустить
1. Клонируйте репозиторий и перейдите в папку проекта.
2. Создайте и активируйте виртуальное окружение:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # для Windows
   ```
3. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```
4. Создайте базу данных в PostgreSQL.
5. Создайте файл `.env` на основе `.env.example` и заполните параметры:
   ```env
   DB_NAME=
   DB_USER=
   DB_PASSWORD=
   DB_HOST=localhost
   DB_PORT=5432
   ```
6. Примените миграции:
   ```bash
   python manage.py migrate
   ```
7. Создайте суперпользователя:
   ```bash
   python manage.py createsuperuser
   ```
8. Загрузите тестовые данные:
   ```bash
   python manage.py load_test_data
   ```
9. Запустите сервер:
   ```bash
   python manage.py runserver
   ```

Админка доступна по адресу: `http://127.0.0.1:8000/admin/`.
