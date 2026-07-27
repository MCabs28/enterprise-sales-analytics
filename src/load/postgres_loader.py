import pandas as pd
from sqlalchemy import create_engine

from src.utils.logger import get_logger

logger = get_logger(__name__)


class PostgresLoader:
    """
    Loads pandas DataFrames into PostgreSQL.
    """

    def __init__(self, database_url: str) -> None:
        self.engine = create_engine(database_url)

    def load_dataframe(
        self,
        dataframe: pd.DataFrame,
        table_name: str,
        if_exists: str = "replace",
    ) -> None:
        """
        Load a DataFrame into PostgreSQL.
        """
        try:
            dataframe.to_sql(
                name=table_name,
                con=self.engine,
                if_exists=if_exists,
                index=False,
            )

            logger.info(
                "Loaded %s rows into '%s'.",
                len(dataframe),
                table_name,
            )

        except Exception:
            logger.exception(
                "Failed to load data into table '%s'.",
                table_name,
            )
            raise
