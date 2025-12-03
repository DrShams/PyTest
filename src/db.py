from sqlalchemy import create_engine#создает подключение к БД
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from src.config import settings

DB_URL = settings.DB_URL
engine = create_engine(DB_URL)
Session = sessionmaker(engine)#sessionmaker - фабрика создающая сессии для общения с БД


class Base(DeclarativeBase):#DeclarativeBase - базовый класс для ORM-моделей
    pass
