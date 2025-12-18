import os
import requests
import pandas as pd

OUTPUT_PATH = "data/shl_catalog.csv"

API_URL = "https://www.shl.com/api/solutions/products"

HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "application/json"
}

def scrape_catalog():
    os.makedirs("data", exist_ok=True)

    all_items = []
    page = 1
    page_size = 50

    while True:
        params = {
            "page": page,
            "pageSize": page_size
        }

        response = requests.get(API_URL, headers=HEADERS, params=params)

        if response.status_code != 200:
            break

        data = response.json()

        items = data.get("items", [])
        if not items:
            break

        for item in items:
            title = item.get("title", "")
            url = item.get("url", "")
            category = item.get("category", "")
            test_type = item.get("testType", "")

            # Ignore Pre-packaged Job Solutions
            if "job" in category.lower():
                continue

            all_items.append({
                "assessment_name": title,
                "url": "https://www.shl.com" + url if url.startswith("/") else url,
                "category": category,
                "test_type": test_type
            })

        print(f"Fetched page {page}, total items: {len(all_items)}")
        page += 1

    df = pd.DataFrame(all_items).drop_duplicates()

    df.to_csv(OUTPUT_PATH, index=False)
    print(f"\n✅ FINAL COUNT: {len(df)} assessments saved to {OUTPUT_PATH}")

if __name__ == "__main__":
    scrape_catalog()
