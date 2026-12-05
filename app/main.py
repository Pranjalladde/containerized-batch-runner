import logging 
from datetime import datetime
from pathlib import Path
from tasks.fetch_records import fetch_records
from tasks.process_records import process_records_in_batches,clear_output_files
def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )


def main():
    setup_logging()
    clear_output_files()
    logging.info("Containerized Batch Runner started")
    logging.info(f"Execution time: {datetime.now()}")

    logging.info("Batch processing application initialized")
   
    file_path = Path(__file__).resolve().parent.parent / "data" / "customers.csv"
    records = fetch_records(file_path)
    processed_count = process_records_in_batches(records,batch_size=2)

    logging.info("Total records processed: %s", processed_count)
    logging.info("Containerized Batch runner Completed")

if __name__ == "__main__":
    main()
