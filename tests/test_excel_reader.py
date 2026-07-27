from pathlib import Path

import pandas as pd
import pytest

from src.extract.excel_reader import ExcelReader

TEST_WORKBOOK = Path("data/raw/Superstore.xls")


def test_get_sheet_names():
    """
    Verify that all worksheet names are returned correctly.
    """
    reader = ExcelReader(TEST_WORKBOOK)

    sheet_names = reader.get_sheet_names()

    assert sheet_names == [
        "Orders",
        "Returns",
        "People",
    ]


def test_read_sheet():
    """
    Verify that a worksheet is loaded as a pandas DataFrame.
    """
    reader = ExcelReader(TEST_WORKBOOK)

    dataframe = reader.read_sheet("Orders")

    assert isinstance(dataframe, pd.DataFrame)
    assert not dataframe.empty


def test_read_workbook():
    """
    Verify that all worksheets are loaded into a dictionary.
    """
    reader = ExcelReader(TEST_WORKBOOK)

    workbook = reader.read_workbook()

    assert isinstance(workbook, dict)

    assert set(workbook.keys()) == {
        "Orders",
        "Returns",
        "People",
    }

    assert all(isinstance(df, pd.DataFrame) for df in workbook.values())


def test_file_not_found():
    """
    Verify that a missing workbook raises FileNotFoundError.
    """
    reader = ExcelReader(Path("data/raw/does_not_exist.xls"))

    with pytest.raises(FileNotFoundError):
        reader.get_sheet_names()


def test_invalid_sheet():
    """
    Verify that requesting a non-existent worksheet raises ValueError.
    """
    reader = ExcelReader(TEST_WORKBOOK)

    with pytest.raises(ValueError):
        reader.read_sheet("InvalidSheet")
