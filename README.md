# APITestTask
Сервис по мониторингу аккумуляторных батарей
Стек технологий:

- [FastAPI](https://fastapi.tiangolo.com/) — backend-фреймворк
- [SQLAlchemy](https://www.sqlalchemy.org/) — ORM
- [PostgreSQL](https://www.postgresql.org/) — база данных
- [Alembic](https://alembic.sqlalchemy.org/) — миграции
- [Pytest](https://docs.pytest.org/) — тестирование
- [Pydantic](https://docs.pydantic.dev/) — валидация данных

Структура проекта:
APIExchangeThings/
├── db/                 # БД и SQLAlchemy модели
        ├── migration/          # Миграции
├── routers/            # FastAPI маршруты
├── schemes/            # Pydantic-схемы
├── tests/               # Тесты
├── alembic.ini
├── main.py             # Точка входа
├── README.md
└── requirements.txt

Запуск сервера: 
uvicorn main:app --reload

Запуск тестов:
pytest