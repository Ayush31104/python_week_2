# Books to Scrape — Python Web Scraper

A clean, ethical, and resilient Python web scraper that extracts structured book data from [books.toscrape.com](https://books.toscrape.com/), handles pagination, respects `robots.txt`, and exports the results to a UTF-8 CSV file for further analysis.

---

## Features

- **Pagination Support:** Automatically detects and follows the "Next" button across multiple pages.
- **Structured Data Extraction:** Captures 4 key fields per item:
  - `title` — Full title of the book
  - `price` — Listed price (properly encoded in UTF-8, e.g., `£51.77`)
  - `rating` — Star rating converted to a numeric integer (`1`–`5`)
  - `url` — Absolute URL to the book's detail page
- **Ethical Scraping:**
  - Checks and respects `robots.txt` using `urllib.robotparser`.
  - Uses a descriptive custom `User-Agent` header.
  - Enforces a configurable request delay (`time.sleep`) between requests to avoid overloading the server.
- **Resilient Error Handling:**
  - Gracefully handles network failures, timeouts, and HTTP `4xx`/`5xx` errors.
  - Provides `"N/A"` fallback values if any HTML element is missing.
- **Clean CSV Export:** Writes results cleanly to `books_data.csv` using Python's built-in `csv` module.

---

## Tech Stack

- **Language:** Python 3.x
- **Libraries:**
  - `requests` — HTTP requests and session management
  - `beautifulsoup4` — HTML parsing and CSS selector extraction
  - `csv` *(standard library)* — Writing structured data to CSV
  - `time` *(standard library)* — Rate-limiting delays between requests
  - `urllib` *(standard library)* — URL resolution (`urljoin`) and `robots.txt` parsing (`RobotFileParser`)

---

## Installation & Setup

1. **Clone or download** this project into a local folder containing `book_scraper.py`.

2. **Install the required dependencies:**
   ```bash
   pip install requests beautifulsoup4
   ```
   *(On macOS/Linux, you may need `pip3` or `python3 -m pip`.)*

---

## Usage

Run the scraper from your terminal inside the project directory:

```bash
python book_scraper.py
```

*(On macOS/Linux, use `python3 book_scraper.py` if needed.)*

### Expected Console Output
```text
Checking robots.txt...
[INFO] No robots.txt found (404). Proceeding cautiously.
Scraping page 1: https://books.toscrape.com/catalogue/page-1.html
  -> Extracted 20 books.
Scraping page 2: https://books.toscrape.com/catalogue/page-2.html
  -> Extracted 20 books.
Scraping page 3: https://books.toscrape.com/catalogue/page-3.html
  -> Extracted 20 books.
[SUCCESS] Saved 60 records to 'books_data.csv'.
```

---

## Output Format (`books_data.csv`)

The scraper creates a UTF-8 encoded CSV file with the following structure:

| title | price | rating | url |
| :--- | :--- | :--- | :--- |
| A Light in the Attic | £51.77 | 3 | `https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html` |
| Tipping the Velvet | £53.74 | 1 | `https://books.toscrape.com/catalogue/tipping-the-velvet_999/index.html` |
| Soumission | £50.10 | 1 | `https://books.toscrape.com/catalogue/soumission_998/index.html` |

---

## Configuration

You can customize the scraper's behavior by modifying the constants at the top of `book_scraper.py`:

| Constant | Default | Description |
| :--- | :--- | :--- |
| `OUTPUT_FILE` | `"books_data.csv"` | Name/path of the generated CSV file. |
| `REQUEST_DELAY` | `1.5` | Delay in seconds between page requests. |
| `MAX_PAGES` | `3` | Maximum number of pages to scrape (`None` for all pages). |
| `TIMEOUT` | `10` | HTTP request timeout in seconds. |
| `USER_AGENT` | `"EducationalBookScraper/1.0 ..."` | Custom User-Agent string sent with requests. |

---

## Project Structure

```text
.
├── book_scraper.py    # Main web scraper script
├── books_data.csv     # Generated output file (created after running)
└── README.md          # Project documentation
```

---

## Disclaimer

This project is intended for educational purposes and targets [books.toscrape.com](https://books.toscrape.com/), a sandbox website created specifically for practicing web scraping. Always review a website's Terms of Service and `robots.txt` before scraping any live site.