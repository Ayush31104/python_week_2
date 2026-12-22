# Python Intern Week 2 — Project Portfolio

This repository contains three standalone Python projects built during Week 2, covering **desktop GUI development**, **file system automation**, and **ethical web scraping**.

---

## Table of Contents

1. [Repository Overview](#repository-overview)
2. [Repository Structure](#repository-structure)
3. [Global Prerequisites](#global-prerequisites)
4. [Task 1: Python Expense Tracker (Tkinter GUI)](#task-1-python-expense-tracker-tkinter-gui)
5. [Task 2: File Organizer](#task-2-file-organizer)
6. [Task 3: Books to Scrape — Python Web Scraper](#task-3-books-to-scrape--python-web-scraper)
7. [License & Disclaimer](#license--disclaimer)

---

## Repository Overview

| # | Project | Description | Key Libraries |
| :-: | :--- | :--- | :--- |
| **1** | **Expense Tracker** | Desktop personal finance GUI with CSV storage, filtering, monthly summaries, and pie charts. | `tkinter`, `csv`, `collections`, `matplotlib` *(optional)* |
| **2** | **File Organizer** | CLI utility that sorts cluttered directories into categorized subfolders with dry-run mode and logging. | Standard Library (`pathlib`, `shutil`, `argparse`, `logging`) |
| **3** | **Books to Scrape** | Ethical web scraper with pagination, `robots.txt` checking, rate limiting, and UTF-8 CSV export. | `requests`, `beautifulsoup4`, `csv`, `urllib` |

---

## Repository Structure

```text
Python-Intern-Week-2/
├── Expense Tracker/
│   ├── expense_manager.py   # Data layer & core business logic (CSV I/O, filtering, summaries)
│   ├── main.py              # Tkinter GUI, menus, tables, event handlers, charting
│   ├── expenses.csv         # Local data store (auto-created on first entry)
│   └── README.md
├── File Organiser/
│   ├── file_organizer.py    # Configurable CLI directory organizer
│   └── README.md
├── Web Scraper/
│   ├── book_scraper.py      # Main web scraper script
│   ├── books_data.csv       # Generated output file (created after running)
│   └── README.md
└── README.md                # Combined front-page repository documentation
```

*(Note: Adjust folder names above if yours differ locally.)*

---

## Global Prerequisites

- **Python 3.8+** installed and available in your PATH:
  ```bash
  python --version
  ```
  *(On macOS/Linux, you may need `python3` and `pip3`.)*

- Optional packages used across the repository:
  ```bash
  pip install matplotlib requests beautifulsoup4
  ```
  *(Each project lists its exact dependencies below.)*

---

## Task 1: Python Expense Tracker (Tkinter GUI)

A desktop personal finance and expense tracking application built with **Python** and **Tkinter**. It separates data persistence and business logic (`expense_manager.py`) from the graphical user interface (`main.py`), storing all data locally in CSV format.

### Key Features
- **Add Expense Entries:** Record date (`YYYY-MM-DD`), category, description, and amount with strict validation.
- **Tabulated View:** View transactions in a scrollable Tkinter `Treeview` table with a dynamically updated total.
- **Multi-Criteria Filtering:** Filter by **category**, **date range** (`From` / `To`), or both, with one-click reset.
- **Monthly Category Summary:** Aggregate spending for any month (`YYYY-MM`) using `collections.defaultdict`, displaying totals and percentage shares sorted highest to lowest.
- **Pie Chart Visualization *(Optional)*:** Embedded **Matplotlib** pie chart inside the Summary tab.
- **CSV File Management:** Auto-loads/saves `expenses.csv`, plus `File > Open CSV` and `File > Save As CSV` dialogs.

### Setup & Usage
```bash
cd "Expense Tracker"

# Optional: install matplotlib for the pie chart
pip install matplotlib

# Run the application
python main.py
```

*(Linux users: if `tkinter` is missing, install it with `sudo apt-get install python3-tk`.)*

### Data Format (`expenses.csv`)
| Column | Type | Format / Notes | Example |
| :--- | :--- | :--- | :--- |
| `date` | String | `YYYY-MM-DD` | `2026-12-22` |
| `category` | String | Non-empty text | `Food` |
| `description` | String | Free text (defaults to `-` if blank) | `Lunch` |
| `amount` | Float | Rounded to 2 decimal places | `250.0` |

### Module Reference (`expense_manager.py`)
| Function | Description |
| :--- | :--- |
| `load_expenses(filename)` | Reads rows from CSV and returns a list of expense dicts. |
| `save_expenses(expenses, filename)` | Writes expense dicts to the specified CSV file. |
| `add_expense(expenses, amount, category, description, date_str, filename)` | Validates input, appends a new entry, saves to CSV, and returns the record. |
| `filter_by_category(expenses, category)` | Returns expenses matching the given category (case-insensitive). |
| `filter_by_date_range(expenses, start_date, end_date)` | Returns expenses within inclusive date bounds. |
| `get_monthly_summary(expenses, month)` | Groups monthly totals by category via `defaultdict` and returns `(grand_total, summary_list)`. |
| `get_categories(expenses)` | Returns a sorted list of unique categories. |

---

## Task 2: File Organizer

A lightweight, configurable Python utility that automatically organizes a cluttered directory by sorting files into categorized subfolders based on their file extensions. Built entirely with the **Python standard library**—no external dependencies required.

### Key Features
- **Automatic Categorization:** Sorts files into `Images`, `Documents`, `Videos`, `Music`, `Code`, and `Others`.
- **Safe Duplicate Handling:** Appends a counter to duplicate filenames instead of overwriting (e.g., `report_1.pdf`, `report_2.pdf`).
- **Dry-Run Mode:** Preview proposed file movements with `--dry-run` before modifying anything.
- **Smart Filtering:** Skips subdirectories, hidden dotfiles, and its own log file.
- **Detailed Logging:** Records every action, skip, and error with timestamps in `organizer.log`.
- **Summary Report:** Prints a clean breakdown of processed, skipped, and errored files.

### Usage
```bash
cd "File Organiser"

# 1. Preview changes safely (recommended first)
python file_organizer.py "/path/to/your/folder" --dry-run

# 2. Organize files for real
python file_organizer.py "/path/to/your/folder"
```

*Always wrap paths containing spaces in double quotes (e.g., `"C:\Users\YourName\Downloads"`).*

### Default Categories
| Category | File Extensions |
| :--- | :--- |
| **Images** | `.jpg`, `.jpeg`, `.png`, `.gif`, `.bmp`, `.svg`, `.webp`, `.tiff`, `.ico` |
| **Documents** | `.pdf`, `.doc`, `.docx`, `.txt`, `.rtf`, `.odt`, `.xls`, `.xlsx`, `.csv`, `.ppt`, `.pptx`, `.md` |
| **Videos** | `.mp4`, `.mkv`, `.avi`, `.mov`, `.wmv`, `.flv`, `.webm` |
| **Music** | `.mp3`, `.wav`, `.flac`, `.aac`, `.ogg`, `.wma`, `.m4a` |
| **Code** | `.py`, `.js`, `.ts`, `.html`, `.css`, `.java`, `.c`, `.cpp`, `.h`, `.cs`, `.go`, `.rs`, `.php`, `.rb`, `.sh`, `.json`, `.yaml`, `.yml`, `.xml`, `.sql` |
| **Others** | Any file extension not listed above |

### Configuration
Add or modify extensions inside `DEFAULT_CATEGORIES` at the top of `file_organizer.py`:
```python
DEFAULT_CATEGORIES: Dict[str, List[str]] = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".svg", ".webp"],
    "Archives": [".zip", ".rar", ".tar", ".gz", ".7z"],  # Example custom category
}
```

---

## Task 3: Books to Scrape — Python Web Scraper

A clean, ethical, and resilient Python web scraper that extracts structured book data from [books.toscrape.com](https://books.toscrape.com/), handles pagination, respects `robots.txt`, and exports the results to a UTF-8 CSV file.

### Key Features
- **Pagination Support:** Automatically detects and follows the "Next" button across pages.
- **Structured Data Extraction:** Captures `title`, `price` (UTF-8, e.g., `£51.77`), `rating` (`1`–`5`), and `url`.
- **Ethical Scraping:** Checks `robots.txt` (`urllib.robotparser`), sends a custom `User-Agent`, and applies a configurable `time.sleep` delay between requests.
- **Resilient Error Handling:** Gracefully handles network failures, timeouts, HTTP `4xx`/`5xx` errors, and missing HTML elements (`"N/A"` fallback).
- **CSV Export:** Writes all scraped records to `books_data.csv`.

### Setup & Usage
```bash
cd "Web Scraper"

# Install required dependencies
pip install requests beautifulsoup4

# Run the scraper
python book_scraper.py
```

### Configuration (`book_scraper.py`)
| Constant | Default | Description |
| :--- | :--- | :--- |
| `OUTPUT_FILE` | `"books_data.csv"` | Name/path of the generated CSV file. |
| `REQUEST_DELAY` | `1.5` | Delay in seconds between page requests. |
| `MAX_PAGES` | `3` | Maximum pages to scrape (`None` for all pages). |
| `TIMEOUT` | `10` | HTTP request timeout in seconds. |
| `USER_AGENT` | `"EducationalBookScraper/1.0 ..."` | Custom User-Agent header. |

### Sample Output (`books_data.csv`)
| title | price | rating | url |
| :--- | :--- | :--- | :--- |
| A Light in the Attic | £51.77 | 3 | `https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html` |
| Tipping the Velvet | £53.74 | 1 | `https://books.toscrape.com/catalogue/tipping-the-velvet_999/index.html` |
| Soumission | £50.10 | 1 | `https://books.toscrape.com/catalogue/soumission_998/index.html` |

---

## License & Disclaimer

- These projects are open-source and intended for educational and personal use (see [MIT License](LICENSE) where applicable).
- The web scraper targets [books.toscrape.com](https://books.toscrape.com/), a sandbox site built specifically for practicing web scraping. Always review a website's Terms of Service and `robots.txt` before scraping any live site.