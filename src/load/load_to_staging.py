import pandas as pd
from src.utils.db import get_engine
from src.utils.logging import get_logger
from src.utils.sql_runner import run_sql_file
import os

logger = get_logger(__name__)

DATA_PATH = "data/raw"


def load_table(csv_file, table_name):
    engine = get_engine()
    df = pd.read_csv(csv_file)

    logger.info("Loading %s rows into %s", len(df), table_name)

    df.to_sql(
        table_name,
        engine,
        schema="staging",
        if_exists="replace",
        index=False
    )


def load_ratings_with_copy():
    """
    Loads ratings using PostgreSQL COPY for performance.
    """
    logger.info("Preparing ratings CSV for COPY")

    ratings = pd.read_csv(f"{DATA_PATH}/ratings.csv")

    ratings["rating_timestamp"] = pd.to_datetime(
        ratings["timestamp"], unit="s"
    )
    ratings = ratings.drop(columns=["timestamp"])

    temp_file = f"{DATA_PATH}/ratings_copy.csv"
    ratings.to_csv(temp_file, index=False)

    logger.info("Starting PostgreSQL COPY for ratings")

    engine = get_engine()
    conn = engine.raw_connection()

    try:
        with conn.cursor() as cur:
            with open(temp_file, "r", encoding="utf-8") as f:
                cur.copy_expert(
                    """
                    COPY staging.ratings (user_id, movie_id, rating, rating_timestamp)
                    FROM STDIN WITH CSV HEADER
                    """,
                    f
                )
        conn.commit()
        logger.info("Ratings loaded successfully via COPY")

    except Exception as e:
        conn.rollback()
        logger.error("COPY failed: %s", e)
        raise

    finally:
        conn.close()
        os.remove(temp_file)

def main():
    run_sql_file("sql/staging.sql")

    load_table(
        f"{DATA_PATH}/movies.csv",
        "movies"
    )

    load_ratings_with_copy()

    logger.info("Staging load completed successfully")

if __name__ == "__main__":
    main()
