import json
import os
from collections import defaultdict


def aggregate_metrics(input_path, output_path):
    """
    Aggregates standardized records into summary metrics.
    """

    # Load transformed data
    with open(input_path, "r", encoding="utf-8") as f:
        records = json.load(f)

    websites = set()
    active_sections = 0
    websites_with_case_study = set()
    content_length_by_section = defaultdict(int)

    for record in records:
        websites.add(record["website"])

        if record["isActive"]:
            active_sections += 1

        if record["section"] == "case_study" and record["isActive"]:
            websites_with_case_study.add(record["website"])

        content_length_by_section[record["section"]] += len(record["content"])

    metrics = {
        "total_websites": len(websites),
        "active_sections": active_sections,
        "websites_with_case_study": len(websites_with_case_study),
        "content_length_by_section": dict(content_length_by_section)
    }

    # Save aggregated metrics
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=4)

    print("✅ Aggregation completed successfully")


if __name__ == "__main__":
    aggregate_metrics(
        input_path="Data/processed/First example/transformed.json",
        output_path="Data/aggregated/metrics.json"
    )
