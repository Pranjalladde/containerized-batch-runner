import logging

def process_batch(records):
    logging.info("Batch processing started")

    processed_count=0

    for record in records:
        logging.info("Processing records: %s", record)
        processed_count+=1

    logging.info("Batch processing completed")
    return processed_count