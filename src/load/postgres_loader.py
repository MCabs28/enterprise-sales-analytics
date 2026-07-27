from sqlalchemy import create_engine
import pandas as pd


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

        dataframe.to_sql(
            name=table_name,
            con=self.engine,
            if_exists=if_exists,
            index=False,
        )

        print(f"Loaded {len(dataframe)} rows into '{table_name}'.")
