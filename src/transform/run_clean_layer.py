from src.utils.sql_runner import run_sql_file
from src.utils.logging import get_logger

logger = get_logger(__name__)

def main():
    logger.info("Starting clean layer transformations")

    run_sql_file("sql/clean.sql")
    run_sql_file("sql/clean_movies.sql")
    run_sql_file("sql/clean_ratings.sql")
    run_sql_file("sql/dimensions.sql")
    run_sql_file("sql/facts.sql")

    logger.info("Transform layer completed successfully")

if __name__ == "__main__":
    main()
