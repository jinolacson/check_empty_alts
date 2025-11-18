"""
Developer: Jino
Project: Check Missing Alt Tool
Date: 2025-11-18
Version: 1.0.0

Description:
A Python-based utility for Nuxt4 (Vue 3) developers to detect:
- Images with missing or empty alt attributes
- Categorization of images into `data-nuxt-img` and regular `<img>` tags
- CSV export for detailed analysis

Features:
- Dynamic base URL input
- Graceful error handling for network issues
- Accessibility and SEO improvement
"""

import requests
from bs4 import BeautifulSoup
import json
import csv

def check_images_for_missing_alt(url):
    try:
        response = requests.get(url)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')

        img_tags = soup.find_all('img')
        nuxt_img_tags = soup.find_all('nuxt-img')

        missing_alt_images = {
            "data_nuxt_img": [],
            "regular_img": []
        }

        for img in img_tags:
            alt = img.get('alt')
            if alt is None or alt.strip() == "":
                if img.has_attr('data-nuxt-img'):
                    missing_alt_images["data_nuxt_img"].append({
                        'tag': img.name,
                        'location': url,
                        'image': str(img)
                    })
                else:
                    missing_alt_images["regular_img"].append({
                        'tag': img.name,
                        'location': url,
                        'image': str(img)
                    })

        for nuxt_img in nuxt_img_tags:
            alt = nuxt_img.get('alt')
            if alt is None or alt.strip() == "":
                missing_alt_images["data_nuxt_img"].append({
                    'tag': nuxt_img.name,
                    'location': url,
                    'image': str(nuxt_img)
                })

        return missing_alt_images

    except requests.exceptions.RequestException as e:
        print(f"Error fetching {url}: {e}")
        return {"data_nuxt_img": [], "regular_img": []}

if __name__ == "__main__":
    base_url = input("Enter the BASE_URL (e.g., https://staging-nuxt3.bywinona.com/): ").strip()

    with open("urls.json", "r") as file:
        urls = json.load(file) # generate this by calling localhost:3000/api/generate-urls

    all_missing_alt_images = {
        "data_nuxt_img": [],
        "regular_img": []
    }

    for url in urls:
        full_url = base_url + url.lstrip("/")
        print(f"Checking {full_url}...")
        missing_alt_images = check_images_for_missing_alt(full_url)
        all_missing_alt_images["data_nuxt_img"].extend(missing_alt_images["data_nuxt_img"])
        all_missing_alt_images["regular_img"].extend(missing_alt_images["regular_img"])

    # Write <img data-nuxt-img> images to a separate CSV
    with open("missing_data_nuxt_img.csv", "w", newline="") as csvfile:
        fieldnames = ["tag", "location", "image"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(all_missing_alt_images["data_nuxt_img"])

    # Write regular <img> images to a separate CSV
    with open("missing_regular_img.csv", "w", newline="") as csvfile:
        fieldnames = ["tag", "location", "image"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(all_missing_alt_images["regular_img"])

    print("Results exported to missing_data_nuxt_img.csv and missing_regular_img.csv")