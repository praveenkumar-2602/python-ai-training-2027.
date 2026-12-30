import csv
from google.cloud import storage

def check_gcs_file(bucket_name,file_path):
    client=storage.client()
    bucket_name=client.bucket(megansoft-ford-dev-v1-hyundai-quarantine)
    blob=client.bucket(
    megansoft-ford-dev-v1-hyundai-quarantine)
 
    with blob.open("rw",encoding="utf-8") as f:
        header=next(f,None)
        if header is None:
            return
        for line in f:
            row=line.strip().split(",")
            if len(row)==3 and row[2]=="cpmleted":
                yeild{
                    "dealer_id": row[0],
                    "amount": float(row[1]),
                    "status": row[2],
                }
record_count = 0
for record in stream_valid_sales("my-sales-bucket", "sales_data_2gb.csv"):
    # send_to_bigquery(record)
    record_count += 1

if record_count == 0:
    print("No record is available.")
else:
    print(f"Processed {record_count} valid records.")