import csv
import logging

def fetch_records(file_path):
    logging.info("Fetching records from CSV file: %s", file_path)

    records=[]
    try:

        with open(file_path,mode="r",newline="",encoding="utf-8") as file:
            reader=csv.DictReader(file)

            for row in reader:
                records.append(row)

        logging.info("Total records fetched :%s",len(records))

        return records
    except FileNotFoundError:
        logging.error("CSV file not found: %s",file_path)
        return[]