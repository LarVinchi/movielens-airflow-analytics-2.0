import pandas as pd
from pathlib import Path
from src.utils.db import get_engine
from src.utils.logging import get_logger
from src.utils.sql import load_named_queries

logger = get_logger(__name__)

REPORTS_DIR = Path("data/reports")
REPORTS_DIR.mkdir(exist_ok=True)

SQL_PATH = "sql/analytics.sql"
QUERIES = load_named_queries(SQL_PATH)


def run_monthly_reports(start_date: str, end_date: str) -> list[str]:
    engine = get_engine()
    outputs = []

    for name, sql in QUERIES.items():
        logger.info("Running analytics: %s", name)

        df = pd.read_sql(
            sql,
            engine,
            params={"start": start_date, "end": end_date}
        )

        output_file = REPORTS_DIR / f"{name}_{start_date}.csv"
        df.to_csv(output_file, index=False)

        logger.info(
            "Saved %s (%d rows)", output_file, len(df)
        )
        outputs.append(str(output_file))

    return outputs
