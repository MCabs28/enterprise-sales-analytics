from src.config.settings import RAW_DATA_PATH
from src.extract.excel_reader import ExcelReader

reader = ExcelReader(RAW_DATA_PATH)

print(reader.get_sheet_names())
