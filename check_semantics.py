import requests
from bs4 import BeautifulSoup
import json
import csv

def check_semantics(url):
    try:
        response = requests.get(url)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')

        # Check for semantic tags
        semantic_tags = {
            "main": bool(soup.find('main')),
            "header": bool(soup.find('header')),
            "footer": bool(soup.find('footer')),
            "article": bool(soup.find('article')),
            "aside": bool(soup.find('aside')),
            "nav": bool(soup.find('nav'))
        }

        return semantic_tags

    except requests.exceptions.RequestException as e:
        print(f"Error fetching {url}: {e}")
        return None

if __name__ == "__main__":
    base_url = input("Enter the BASE_URL (e.g., https://staging-nuxt3.bywinona.com/): ").strip()

    with open("urls.json", "r") as file:
        urls = json.load(file)

    results = []
    for url in urls:
        full_url = base_url + url.lstrip("/")
        print(f"Checking {full_url}...")
        semantic_tags = check_semantics(full_url)
        if semantic_tags:
            results.append({"url": full_url, **semantic_tags})

    # Write results to a CSV file
    with open("semantic_check_results.csv", "w", newline="") as csvfile:
        fieldnames = ["url", "main", "header", "footer", "article", "aside", "nav"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(results)

    print("Semantic check results exported to semantic_check_results.csv")