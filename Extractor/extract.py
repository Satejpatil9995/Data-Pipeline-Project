from bs4 import BeautifulSoup
import os
import json


def extract_content(html_file_path, output_path):
    """
    Reads raw HTML and extracts text sections.
    """

    # Read raw HTML
    with open(html_file_path, "r", encoding="utf-8") as f:
        soup = BeautifulSoup(f, "html.parser")

    # Extract sections safely
    navbar = soup.find("nav")
    footer = soup.find("footer")

    extracted_data = {
        "navbar": navbar.get_text(strip=True) if navbar else "",
        "footer": footer.get_text(strip=True) if footer else "",
        "homepage": soup.get_text(separator=" ", strip=True),
        "case_study": ""  # not available for now
    }

    # Save extracted content
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(extracted_data, f, indent=4)

    print("✅ Content extracted successfully")


if __name__ == "__main__":
    extract_content(
        html_file_path="Data/raw/First example/homepage.html",
        output_path="Data/processed/First example/extracted.json"
    )
