import csv
import time
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from urllib.robotparser import RobotFileParser

# Configuration
BASE_URL = "https://books.toscrape.com/"
START_URL = urljoin(BASE_URL, "catalogue/page-1.html")
ROBOTS_URL = urljoin(BASE_URL, "robots.txt")
OUTPUT_FILE = "books_data.csv"

USER_AGENT = "EducationalBookScraper/1.0 (+https://example.com/bot-info)"
HEADERS = {"User-Agent": USER_AGENT}
REQUEST_DELAY = 1.5  # Seconds to wait between page requests
MAX_PAGES = 3        # Set to None to scrape all pages
TIMEOUT = 10         # Seconds before a request times out

# Map rating class words to numeric values
RATING_MAP = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5,
}


def can_scrape(url: str, user_agent: str) -> bool:
    """Checks the site's robots.txt to verify scraping is allowed."""
    rp = RobotFileParser()
    try:
        response = requests.get(ROBOTS_URL, headers=HEADERS, timeout=TIMEOUT)
        if response.status_code == 200:
            rp.parse(response.text.splitlines())
            return rp.can_fetch(user_agent, url)
        elif response.status_code == 404:
            # If no robots.txt exists, scraping is generally permitted
            print(f"[INFO] No robots.txt found ({response.status_code}). Proceeding cautiously.")
            return True
        else:
            print(f"[WARN] Could not verify robots.txt (Status: {response.status_code}). Proceeding cautiously.")
            return True
    except requests.RequestException as e:
        print(f"[ERROR] Failed to fetch robots.txt: {e}")
        return False


def fetch_page(url: str, session: requests.Session) -> str | None:
    """Fetches HTML content with error and timeout handling."""
    try:
        response = session.get(url, headers=HEADERS, timeout=TIMEOUT)
        response.raise_for_status()  # Raises HTTPError for 4xx/5xx responses
        # Ensure proper UTF-8 decoding (fixes encoding glitches like 'Â£')
        response.encoding = "utf-8"
        return response.text
    except requests.exceptions.Timeout:
        print(f"[ERROR] Request timed out for URL: {url}")
    except requests.exceptions.HTTPError as e:
        print(f"[ERROR] HTTP error {e.response.status_code} for URL: {url}")
    except requests.exceptions.RequestException as e:
        print(f"[ERROR] Network error while fetching {url}: {e}")
    return None


def parse_books(html: str, current_url: str) -> tuple[list[dict], str | None]:
    """Parses book data from HTML and returns (list_of_books, next_page_url)."""
    soup = BeautifulSoup(html, "html.parser")
    books = []

    articles = soup.select("article.product_pod")
    for article in articles:
        # 1. Title & 4. URL
        title_tag = article.select_one("h3 a")
        if title_tag:
            title = title_tag.get("title", "N/A").strip()
            relative_url = title_tag.get("href", "")
            full_url = urljoin(current_url, relative_url) if relative_url else "N/A"
        else:
            title = "N/A"
            full_url = "N/A"

        # 2. Price
        price_tag = article.select_one("p.price_color")
        price = price_tag.get_text(strip=True) if price_tag else "N/A"

        # 3. Rating
        rating_tag = article.select_one("p.star-rating")
        rating = "N/A"
        if rating_tag and rating_tag.has_attr("class"):
            # Class list looks like ['star-rating', 'Three']
            classes = rating_tag["class"]
            for cls in classes:
                if cls in RATING_MAP:
                    rating = RATING_MAP[cls]
                    break

        books.append({
            "title": title,
            "price": price,
            "rating": rating,
            "url": full_url,
        })

    # Pagination: find the 'Next' button link
    next_tag = soup.select_one("li.next a")
    next_url = urljoin(current_url, next_tag["href"]) if (next_tag and next_tag.has_attr("href")) else None

    return books, next_url


def save_to_csv(data: list[dict], filename: str) -> None:
    """Writes extracted book records to a UTF-8 CSV file."""
    fieldnames = ["title", "price", "rating", "url"]
    with open(filename, mode="w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)
    print(f"[SUCCESS] Saved {len(data)} records to '{filename}'.")


def main():
    current_url = START_URL
    all_books = []
    page_count = 0

    print("Checking robots.txt...")
    if not can_scrape(current_url, USER_AGENT):
        print(f"[ABORT] Scraping disallowed by robots.txt for {current_url}")
        return

    with requests.Session() as session:
        while current_url and (MAX_PAGES is None or page_count < MAX_PAGES):
            page_count += 1
            print(f"Scraping page {page_count}: {current_url}")

            if not can_scrape(current_url, USER_AGENT):
                print(f"[SKIP] Disallowed by robots.txt: {current_url}")
                break

            html = fetch_page(current_url, session)
            if not html:
                print(f"[STOP] Stopping due to fetch failure on page {page_count}.")
                break

            books, next_url = parse_books(html, current_url)
            all_books.extend(books)
            print(f"  -> Extracted {len(books)} books.")

            current_url = next_url

            # Respectful delay before the next request
            if current_url and (MAX_PAGES is None or page_count < MAX_PAGES):
                time.sleep(REQUEST_DELAY)

    if all_books:
        save_to_csv(all_books, OUTPUT_FILE)
    else:
        print("[WARN] No data collected. CSV file was not created.")


if __name__ == "__main__":
    main()