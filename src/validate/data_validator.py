import pandas as pd


class DataValidator:
    """
    Performs data quality checks on processed datasets.
    """

    def __init__(self, dataframe: pd.DataFrame) -> None:
        self.df = dataframe

    def validate_not_empty(self) -> bool:
        """
        Check if dataframe contains records.
        """
        return not self.df.empty

    def validate_required_columns(self, required_columns: list[str]) -> bool:
        """
        Check if required columns exist.
        """
        return set(required_columns).issubset(self.df.columns)

    def validate_missing_values(self) -> bool:
        """
        Check if dataframe contains missing values.
        """
        return not self.df.isnull().any().any()

    def validate_duplicates(self) -> bool:
        """
        Check if dataframe contains duplicate rows.
        """
        return not self.df.duplicated().any()

    def validate(self, required_columns: list[str]) -> bool:
        """
        Run all validation checks.
        """

        checks = [
            self.validate_not_empty(),
            self.validate_required_columns(required_columns),
            self.validate_missing_values(),
            self.validate_duplicates(),
        ]

        return all(checks)
