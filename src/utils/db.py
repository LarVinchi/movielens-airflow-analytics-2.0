from sqlalchemy import create_engine
from src.config.settings import settings

def get_engine():
    """
    Creates a SQLAlchemy engine for PostgreSQL.
    """
    engine = create_engine(
        f"postgresql+psycopg2://{settings.DB_USER}:"
        f"{settings.DB_PASSWORD}@{settings.DB_HOST}:"
        f"{settings.DB_PORT}/{settings.DB_NAME}"
    )
    return engine
