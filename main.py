"""
Web Scraper for Alwadifa-Maroc Internal Competitions
---------------------------------------------------
This script scrapes job listings from https://alwadifa-maroc.com/concourInterne/index
and saves the extracted data to a JSON file.

Features:
- Extracts all news items from the site
- Supports Arabic text reshaping for proper display
- Allows searching by specialty keyword (e.g., "هندسة")

Author: Ayman Bhg
GitHub: https://github.com/ayman-bhg/
"""

import json
import requests
from bs4 import BeautifulSoup
from bidi.algorithm import get_display
import arabic_reshaper


def fetch_data(url: str) -> list:
    """Fetch and parse all job elements from the given URL."""
    response = requests.get(url)
    if response.status_code != 200:
        print(f" Failed to fetch page. Status code: {response.status_code}")
        return []

    soup = BeautifulSoup(response.text, "html.parser")
    elements = soup.find_all(class_="news-item")

    data_list = []
    for element in elements:
        data_list.append({
            "tag": element.name,
            "text": element.text.strip(),
            "attributes": dict(element.attrs)
        })

    return data_list


def save_to_json(data: list, filename: str = "all_elements.json") -> None:
    """Save extracted data to a JSON file."""
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)
    print(f" Data saved to {filename}")


def load_from_json(filename: str = "all_elements.json") -> list:
    """Load data from a JSON file."""
    with open(filename, "r", encoding="utf-8") as file:
        return json.load(file)


def display_all(data: list) -> None:
    """Display all job items with proper Arabic text reshaping."""
    for index, item in enumerate(data, start=1):
        text = arabic_reshaper.reshape(item.get("text", ""))
        bidi_text = get_display(text)
        print(f"{index}. {bidi_text}")


def search_by_keyword(data: list, keyword: str) -> None:
    """Search and display items containing the given Arabic keyword."""
    results_found = False
    for index, item in enumerate(data, start=1):
        if keyword in item.get("text", ""):
            reshaped = arabic_reshaper.reshape(item["text"])
            bidi_text = get_display(reshaped)
            print(f"{index}. {bidi_text}")
            results_found = True
    if not results_found:
        print(f" No results found for '{keyword}'.")


def main():
    url = "https://alwadifa-maroc.com/concourInterne/index"
    data = fetch_data(url)

    if not data:
        return

    save_to_json(data)
    data = load_from_json()

    print("\n All Available Job Offers:\n")
    display_all(data)

    print("\n Filter by Specialty:\n")
    search_by_keyword(data, "هندسة")


if __name__ == "__main__":
    main()
