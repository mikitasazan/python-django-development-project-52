# Менеджер задач (Python)

[![Hexlet check](https://github.com/mikitasazan/python-django-development-project-52/actions/workflows/hexlet-check.yml/badge.svg)](https://github.com/mikitasazan/python-django-development-project-52/actions/workflows/hexlet-check.yml)

Веб-приложение для управления задачами: пользователи, статусы, метки,
исполнители, фильтрация и контроль прав доступа.

## Локальный запуск

Нужны Python 3.12+ и `uv`.

```bash
uv run --python 3.12 --with-requirements requirements.txt python manage.py migrate
SECRET_KEY=local-test-key DEBUG=True uv run --python 3.12 --with-requirements requirements.txt python manage.py runserver
```

Приложение откроется на http://127.0.0.1:8000/.

## Проверки

```bash
SECRET_KEY=local-test-key DEBUG=True uv run --python 3.12 --with-requirements requirements.txt python manage.py test
```

## Технологии

- Python
- Django
- SQLite для локальной разработки и PostgreSQL для production
- django-filter
- Tailwind CSS
