import logging
import csv
from pathlib import Path

def create_batches(records,batch_size):
    for i in range(0,len(records),batch_size):
        yield records[i:i +batch_size]

def validate_records(record):
    required_feilds=["id","name","city"]

    for feild in required_feilds:
        if not record.get(feild) or not record[feild].strip():
            return False, f"Missing required feild: {feild}"
    return True,None

def save_failed_record(record, error_message):

    file_path = Path(__file__).resolve().parent.parent / "logs" / "failed_records.csv"

    file_exists = file_path.exists()

    with open(file_path, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["id", "name", "city", "error"]
        )

        if not file_exists:
            writer.writeheader()

        failed_record = record.copy()
        failed_record["error"] = error_message

        writer.writerow(failed_record)

    logging.info("Failed record saved: %s", record.get("id"))

def process_batch(records):
    logging.info("Batch processing started")

    processed_count=0
    failed_count=0

    for record in records:
        is_valid,error_message=validate_records(record)
        if not is_valid:
            logging.error(
                "Invalid record %s: %s",
                record.get("id"),
                error_message
            )
            save_failed_record(record, error_message)
            failed_count+=1
            continue
        
        logging.info("Processing records: %s", record)
        processed_count+=1

    logging.info("Batch processing completed")
    logging.info("Successfully processed: %s", processed_count)
    logging.info("Failed records: %s", failed_count)
    return processed_count



def process_records_in_batches(records,batch_size):
    total_processed=0
    batch_number=1

    for batch in create_batches(records,batch_size):
        logging.info("Processing batch: %s",batch_number)

        processed_count=process_batch(batch)

        total_processed+=processed_count
        batch_number+=1

    return total_processed





