from pathlib import Path
import logging

import pandas as pd

logger = logging.getLogger(__name__)


class ExcelReader:
    """
    Reads Excel workbooks and returns pandas DataFrames.
    """

    def __init__(self, file_path: Path) -> None:
        """
        Initialize the ExcelReader with the path to an Excel workbook.

        Args:
            file_path: Path to the Excel workbook.
        """
        self.file_path = file_path

        logger.debug(
            "ExcelReader initialized with file: %s",
            self.file_path,
        )

    def _validate_file_exists(self) -> None:
        """
        Ensure the Excel workbook exists before reading.

        Raises:
            FileNotFoundError: If the workbook does not exist.
        """
        logger.debug(
            "Validating workbook: %s",
            self.file_path,
        )

        if not self.file_path.exists():
            logger.error(
                "Workbook does not exist: %s",
                self.file_path,
            )
            raise FileNotFoundError(f"Excel file not found: {self.file_path}")

        logger.info(
            "Workbook found: %s",
            self.file_path,
        )

    def get_sheet_names(self) -> list[str]:
        """
        Return all worksheet names in the Excel workbook.

        Returns:
            A list containing the names of all worksheets.

        Raises:
            FileNotFoundError: If the workbook does not exist.
            RuntimeError: If the workbook cannot be inspected.
        """
        self._validate_file_exists()

        logger.info(
            "Inspecting workbook: %s",
            self.file_path,
        )

        try:
            workbook = pd.ExcelFile(self.file_path)

            logger.info("Workbook loaded successfully.")

            logger.debug(
                "Workbook contains %d sheet(s): %s",
                len(workbook.sheet_names),
                workbook.sheet_names,
            )

            return workbook.sheet_names

        except Exception as exc:
            logger.exception(
                "Failed to inspect workbook: %s",
                self.file_path,
            )
            raise RuntimeError(f"Failed to inspect workbook: {self.file_path}") from exc

    def read_sheet(self, sheet_name: str) -> pd.DataFrame:
        """
        Read a single worksheet from the Excel workbook.

        Args:
            sheet_name: Name of the worksheet to read.

        Returns:
            A pandas DataFrame containing the worksheet data.

        Raises:
            FileNotFoundError: If the workbook does not exist.
            ValueError: If the worksheet does not exist.
            RuntimeError: If the worksheet cannot be read.
        """
        self._validate_file_exists()

        logger.info(
            "Reading worksheet '%s' from %s",
            sheet_name,
            self.file_path,
        )

        try:
            dataframe = pd.read_excel(
                self.file_path,
                sheet_name=sheet_name,
            )

            logger.info(
                "Worksheet '%s' loaded successfully.",
                sheet_name,
            )

            logger.debug(
                "Worksheet '%s' shape: %d rows, %d columns",
                sheet_name,
                dataframe.shape[0],
                dataframe.shape[1],
            )

            return dataframe

        except ValueError as exc:
            logger.exception(
                "Worksheet '%s' not found.",
                sheet_name,
            )
            raise ValueError(f"Worksheet '{sheet_name}' not found.") from exc

        except Exception as exc:
            logger.exception(
                "Failed to read worksheet '%s'.",
                sheet_name,
            )
            raise RuntimeError(f"Failed to read worksheet '{sheet_name}'.") from exc

    def read_workbook(self) -> dict[str, pd.DataFrame]:
        """
        Read all worksheets from the Excel workbook.

        Returns:
            A dictionary where the keys are worksheet names and the
            values are pandas DataFrames.

        Raises:
            FileNotFoundError: If the workbook does not exist.
            RuntimeError: If the workbook cannot be read.
        """
        self._validate_file_exists()

        logger.info(
            "Reading workbook: %s",
            self.file_path,
        )

        try:
            workbook = pd.read_excel(
                self.file_path,
                sheet_name=None,
            )

            logger.info(
                "Workbook loaded successfully with %d worksheet(s).",
                len(workbook),
            )

            logger.debug(
                "Worksheet names: %s",
                list(workbook.keys()),
            )

            return workbook

        except Exception as exc:
            logger.exception(
                "Failed to read workbook: %s",
                self.file_path,
            )
            raise RuntimeError(f"Failed to read workbook: {self.file_path}") from exc
