import requests
import os
import json
from datetime import datetime


def crawl_website(url, save_dir):
    """
    Fetches raw HTML from a website and stores it along with metadata.
    This simulates raw S3 storage.
    """

    # Create folder if it does not exist
    os.makedirs(save_dir, exist_ok=True)

    try:
        # Send HTTP request
        response = requests.get(url, timeout=10)

        # Save raw HTML
        html_path = os.path.join(save_dir, "homepage.html")
        with open(html_path, "w", encoding="utf-8") as f:
            f.write(response.text)

        # Prepare metadata
        metadata = {
            "url": url,
            "status_code": response.status_code,
            "crawl_timestamp": datetime.utcnow().isoformat()
        }

        # Save metadata
        metadata_path = os.path.join(save_dir, "metadata.json")
        with open(metadata_path, "w", encoding="utf-8") as f:
            json.dump(metadata, f, indent=4)

        print("✅ Crawling completed successfully")

    except Exception as e:
        print("❌ Crawling failed:", str(e))


if __name__ == "__main__":
    crawl_website(
        url="https://www.iana.org/help/example-domains",
        save_dir="Data/raw/iana_example"
    )
