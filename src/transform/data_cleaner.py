import logging

import pandas as pd

logger = logging.getLogger(__name__)


class DataCleaner:
    """
    Cleans and prepares raw data for analysis.
    """

    def __init__(self, dataframe: pd.DataFrame) -> None:
        """
        Initialize the DataCleaner.

        Args:
            dataframe: Raw pandas DataFrame.
        """
        self.dataframe = dataframe.copy()

        logger.debug(
            "DataCleaner initialized with %d rows and %d columns.",
            self.dataframe.shape[0],
            self.dataframe.shape[1],
        )

    def standardize_column_names(self) -> pd.DataFrame:
        """
        Convert column names to lowercase with underscores.
        """

        logger.info("Standardizing column names.")

        self.dataframe.columns = (
            self.dataframe.columns.str.strip()
            .str.lower()
            .str.replace(r"[^\w]+", "_", regex=True)
            .str.strip("_")
        )

        return self.dataframe

    def remove_duplicates(self) -> pd.DataFrame:
        """
        Remove duplicate rows.
        """

        before = len(self.dataframe)

        self.dataframe = self.dataframe.drop_duplicates()

        removed = before - len(self.dataframe)

        logger.info(
            "Removed %d duplicate rows.",
            removed,
        )

        return self.dataframe

    def trim_whitespace(self) -> pd.DataFrame:
        """
        Remove leading and trailing whitespace from text columns.
        """

        logger.info("Trimming whitespace from string columns.")

        object_columns = self.dataframe.select_dtypes(include="object").columns

        self.dataframe[object_columns] = self.dataframe[object_columns].apply(
            lambda column: column.str.strip()
        )

        return self.dataframe

    def fill_missing_values(self) -> pd.DataFrame:
        """
        Replace missing text values with 'Unknown'.
        """

        logger.info("Filling missing values.")

        object_columns = self.dataframe.select_dtypes(include="object").columns

        self.dataframe[object_columns] = self.dataframe[object_columns].fillna(
            "Unknown"
        )

        return self.dataframe

    def clean(self) -> pd.DataFrame:
        """
        Execute the complete cleaning pipeline.
        """

        logger.info("Starting data cleaning pipeline.")

        self.standardize_column_names()
        self.remove_duplicates()
        self.trim_whitespace()
        self.fill_missing_values()

        logger.info("Data cleaning completed.")

        return self.dataframe
