from pathlib import Path

import pandas as pd


class ExcelReader:
    """
    Reads Excel workbooks and returns pandas DataFrames.
    """

    def __init__(self, file_path: Path) -> None:
        self.file_path = file_path

    def get_sheet_names(self) -> list[str]:
        """
        Return all worksheet names in the Excel workbook.
        """
        workbook = pd.ExcelFile(self.file_path)

        return workbook.sheet_names
