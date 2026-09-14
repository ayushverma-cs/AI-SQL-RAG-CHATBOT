from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError

from .config import get_settings


settings = get_settings()
engine = create_engine(settings.mysql_url, pool_pre_ping=True)


def check_database() -> bool:
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        return True
    except SQLAlchemyError:
        return False


def run_read_only_query(query: str) -> list[dict]:
    with engine.connect() as connection:
        result = connection.execute(text(query))
        return [dict(row._mapping) for row in result]
