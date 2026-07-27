from src.config.settings import RAW_DATA_PATH, DATABASE_URL
from src.extract.excel_reader import ExcelReader
from src.transform.data_cleaner import DataCleaner
from src.validate.data_validator import DataValidator
from src.load.postgres_loader import PostgresLoader

print(DATABASE_URL)

# Extract

reader = ExcelReader(RAW_DATA_PATH)


orders = reader.read_sheet("Orders")

# Transform

cleaner = DataCleaner(orders)

clean_orders = cleaner.clean()

# Validate

required_columns = [
    "order_id",
    "customer_name",
    "sales",
    "profit",
]

validator = DataValidator(clean_orders)

is_valid = validator.validate(required_columns)

# Load

if is_valid:
    print("Validation passed")

    loader = PostgresLoader(DATABASE_URL)

    loader.load_dataframe(
        dataframe=clean_orders,
        table_name="orders",
    )

    print("Pipeline completed successfully.")

else:
    print("Validation failed")
