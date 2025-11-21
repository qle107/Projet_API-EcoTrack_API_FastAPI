import csv
import os
from io import StringIO

# Folders
FOLDER_A = "data\pre_convert"  # Source folder with OpenAQ CSV files
FOLDER_B = "data\post_convert"  # Destination folder for converted CSVs

# Make sure output folder exists
os.makedirs(FOLDER_B, exist_ok=True)

def convert_openaq_to_upload_csv(openaq_csv_content):
    """Convert OpenAQ CSV content to the format your upload_csv endpoint expects."""
    input_csv = StringIO(openaq_csv_content)
    reader = csv.DictReader(input_csv)

    output_rows = []

    for row in reader:
        output = {}
        output["type"] = row["parameter"]
        output["value"] = float(row["value"])
        output["unit"] = row["unit"].replace("µg/m³", "µg/m3")
        output["timestamp"] = row["datetimeLocal"]  # use local datetime
        output["postal_code"] = row["location_name"]  # replace with actual postal mapping if available
        output["source"] = "OpenAQ"
        output_rows.append(output)

    # Convert to CSV string
    output_csv_io = StringIO()
    writer = csv.DictWriter(output_csv_io, fieldnames=["type","value","unit","timestamp","postal_code","source"])
    writer.writeheader()
    writer.writerows(output_rows)

    return output_csv_io.getvalue()


# Process all CSV files in folder A
for filename in os.listdir(FOLDER_A):
    if filename.endswith(".csv"):
        input_path = os.path.join(FOLDER_A, filename)
        output_path = os.path.join(FOLDER_B, filename)  # same filename, different folder

        with open(input_path, "r", encoding="utf-8") as f:
            content = f.read()

        converted_csv = convert_openaq_to_upload_csv(content)

        with open(output_path, "w", encoding="utf-8", newline="") as f:
            f.write(converted_csv)

        print(f"Converted {filename} -> {output_path}")

print("All files processed.")
