from src.config.settings import DATABASE_URL, RAW_DATA_PATH
from src.extract.excel_reader import ExcelReader
from src.load.postgres_loader import PostgresLoader
from src.transform.data_cleaner import DataCleaner
from src.utils.logger import get_logger
from src.validate.data_validator import DataValidator

logger = get_logger(__name__)


def main() -> None:
    """
    Run the Enterprise Sales Analytics ETL pipeline.
    """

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
        logger.info("Validation passed.")

        loader = PostgresLoader(DATABASE_URL)

        loader.load_dataframe(
            dataframe=clean_orders,
            table_name="orders",
        )

        logger.info("Pipeline completed successfully.")

    else:
        logger.error("Validation failed.")


if __name__ == "__main__":
    main()
