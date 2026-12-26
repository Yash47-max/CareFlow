
from pathlib import Path
import logging

from extract import extract_data
from transform import transform_data
from validate import validate_data
from load import load_data


# Create the logs folder automatically
project_folder = Path(__file__).resolve().parent
log_folder = project_folder / "logs"
log_folder.mkdir(exist_ok=True)

# Define where the log file will be stored
log_file = log_folder / "careflow_etl.log"

# Configure logging to save messages in a file and show them in Terminal
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(log_file, encoding="utf-8"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


def main():
    try:
        logger.info("========== CAREFLOW ETL STARTED ==========")

        logger.info("Starting data extraction")
        raw_df = extract_data()

        logger.info("Starting data transformation")
        curated_df = transform_data(raw_df)

        logger.info("Starting data validation")
        validated_df = validate_data(curated_df)

        logger.info("Starting MySQL loading")
        load_data(validated_df)

        logger.info("ETL PIPELINE COMPLETED SUCCESSFULLY")
        logger.info("Total records processed: %s", len(validated_df))
        logger.info("Total columns: %s", len(validated_df.columns))

    except Exception:
        logger.exception("ETL PIPELINE FAILED")
        raise

    finally:
        logger.info("========== CAREFLOW ETL FINISHED ==========")


if __name__ == "__main__":
    main()
