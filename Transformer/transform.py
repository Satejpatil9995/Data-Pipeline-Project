import json
import os
from datetime import datetime


def transform_extracted_data(input_path, output_path, website_name):
    """
    Transforms extracted content into standardized records.
    """

    # Load extracted data
    with open(input_path, "r", encoding="utf-8") as f:
        extracted_data = json.load(f)

    records = []

    for section, content in extracted_data.items():
        record = {
            "website": website_name,
            "section": section,
            "content": content,
            "crawl_timestamp": datetime.utcnow().isoformat(),
            "isActive": True if content.strip() else False
        }
        records.append(record)

    # Save transformed data
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=4)

    print("✅ Data transformed successfully")


if __name__ == "__main__":
    transform_extracted_data(
        input_path="Data/processed/First example/extracted.json",
        output_path="Data/processed/First example/transformed.json",
        website_name="First example"
    )
