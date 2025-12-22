from pathlib import Path
from sqlalchemy import text
from src.utils.db import get_engine
from src.utils.logging import get_logger

logger = get_logger(__name__)

def run_sql_file(sql_file_path: str) -> None:
    """
    Executes a SQL file containing one or more SQL statements.
    Designed for schema creation, transformations, and modeling.
    """
    sql_path = Path(sql_file_path)

    if not sql_path.exists():
        raise FileNotFoundError(f"SQL file not found: {sql_file_path}")

    logger.info("Executing SQL file: %s", sql_file_path)

    engine = get_engine()

    with engine.begin() as conn:
        sql = sql_path.read_text(encoding="utf-8")

        try:
            conn.execute(text(sql))
        except Exception as e:
            logger.error("Failed executing SQL file: %s", sql_file_path)
            raise

    logger.info("Successfully executed: %s", sql_file_path)
