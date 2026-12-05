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

    existing_ids = set()

    if file_path.exists():
        with open(file_path, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for existing_record in reader:
                if existing_record.get("id"):
                    existing_ids.add(existing_record["id"])
    if str(record.get("id")) in existing_ids:
        logging.info("Duplicate failed record skipped: %s", record.get("id"))
        return
    file_needs_header = not file_path.exists() or file_path.stat().st_size == 0

    with open(file_path, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["id", "name", "city", "error"]
        )

        if file_needs_header:
            writer.writeheader()

        failed_record = record.copy()
        failed_record["error"] = error_message

        writer.writerow(failed_record)

    logging.info("Failed record saved: %s", record.get("id"))

    
def save_successful_record(record):

    file_path = Path(__file__).resolve().parent.parent / "logs" / "successful_records.csv"

    file_needs_header = not file_path.exists() or file_path.stat().st_size == 0
    with open(file_path, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["id", "name", "city"]
        )

        if  file_needs_header:
            writer.writeheader()

        writer.writerow(record)

    logging.info("Successful record saved: %s", record.get("id"))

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
        save_successful_record(record)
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

def clear_output_files():
    logs_path = Path(__file__).resolve().parent.parent / "logs"

    (logs_path / "failed_records.csv").write_text("", encoding="utf-8")
    (logs_path / "successful_records.csv").write_text("", encoding="utf-8")




