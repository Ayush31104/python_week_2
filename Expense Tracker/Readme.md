# Python Expense Tracker (Tkinter GUI)

A desktop personal finance and expense tracking application built with **Python** and **Tkinter**. The project uses a modular structure that separates data persistence and business logic (`expense_manager.py`) from the graphical user interface (`main.py`).

---

## Table of Contents
1. [Overview](#overview)
2. [Features](#features)
3. [Project Architecture](#project-architecture)
4. [Tech Stack & Dependencies](#tech-stack--dependencies)
5. [Complete Installation & Setup](#complete-installation--setup)
6. [Usage Guide](#usage-guide)
7. [Data Storage Format](#data-storage-format)
8. [Module Reference](#module-reference)
9. [Troubleshooting](#troubleshooting)
10. [Future Enhancements](#future-enhancements)
11. [License](#license)

---

## Overview

This application helps users record, organize, and analyze daily expenses through a lightweight desktop GUI without requiring an external database server. All entries are persisted locally in standard CSV format, making data portable and easy to inspect or back up in spreadsheet tools like Microsoft Excel or Google Sheets.

---

## Features

- **Add Expense Entries:** Record date (`YYYY-MM-DD`), category, description, and amount with input validation (positive numeric amounts, required categories, and strict date formatting).
- **Tabulated Expense View:** View all saved transactions in a scrollable Tkinter `Treeview` table with a dynamically updated total.
- **Multi-Criteria Filtering:** Filter visible transactions by **category**, **date range** (`From` / `To`), or a combination of both, with one-click reset.
- **Monthly Category Summary:** Aggregate spending for any target month (`YYYY-MM`) using `collections.defaultdict`, displaying each category's total spend and percentage share, sorted from highest to lowest.
- **Spending Distribution Visualization (Optional):** Embedded **Matplotlib** pie chart rendered directly inside the Summary tab to visualize category proportions.
- **CSV File Management:** Automatic loading and saving to `expenses.csv`, plus `File > Open CSV` and `File > Save As CSV` dialogs for managing multiple ledgers.

---

## Project Architecture

```text
expense_tracker/
├── expense_manager.py   # Data layer & core business logic (CSV I/O, validation, filtering, summaries)
├── main.py              # Presentation layer (Tkinter GUI, menus, tables, event handlers, charting)
├── expenses.csv         # Local data store (auto-created on first entry)
└── README.md            # Complete project documentation & setup guide
```

---

## Tech Stack & Dependencies

- **Language:** Python 3.8+
- **GUI Framework:** `tkinter` / `ttk` *(Python Standard Library)*
- **Data Handling:** `csv`, `os`, `datetime`, `collections.defaultdict` *(Python Standard Library)*
- **Visualization *(Optional)*:** `matplotlib`

---

## Complete Installation & Setup

Follow all steps below in order to set up and run the project locally.

### Step 1: Verify Python Installation
Ensure Python 3.8 or higher is installed on your system:
```bash
python --version
```
*(On macOS/Linux, you may need to use `python3 --version`.)*

### Step 2: Set Up the Project Directory
Clone the repository or place the downloaded files (`expense_manager.py` and `main.py`) in the same folder:
```bash
git clone https://github.com/your-username/expense-tracker.git
cd expense-tracker
```

### Step 3: Create & Activate a Virtual Environment *(Recommended)*
```bash
# Create virtual environment
python -m venv venv

# Activate on Windows (Command Prompt)
venv\Scripts\activate

# Activate on Windows (PowerShell)
venv\Scripts\Activate.ps1

# Activate on macOS / Linux
source venv/bin/activate
```

### Step 4: Install Optional Dependencies
The core app works with zero external packages. To enable the **Monthly Spending Pie Chart**, install `matplotlib`:
```bash
pip install matplotlib
```

*(Note for some Linux users: if `tkinter` is not bundled with your Python build, install it via `sudo apt-get install python3-tk`.)*

### Step 5: Run the Application
```bash
python main.py
```
On first run, adding an expense will automatically generate `expenses.csv` in your project directory.

---

## Usage Guide

### 1. Managing Expenses (`Expenses` Tab)
- **Adding an Entry:** The date field defaults to today (`YYYY-MM-DD`). Select or type a category, enter a positive amount, add an optional description, and click **Add**. The entry is validated, appended to the table, and saved immediately to the active CSV file.
- **Filtering:** Choose a category from the dropdown and/or enter start (`From`) and end (`To`) dates in `YYYY-MM-DD` format, then click **Apply**. The table and bottom total update to reflect only matching entries. Click **Reset** to restore the full list.

### 2. Analyzing Monthly Spending (`Monthly Summary` Tab)
- Enter a month in `YYYY-MM` format (defaults to the current month) and click **Show Summary**.
- The **Category Totals** table displays each category's total spend, percentage share of monthly spending, and the overall monthly total.
- If `matplotlib` is installed, the **Pie Chart** panel renders the spending breakdown visually.

### 3. Switching or Exporting Files (`File` Menu)
- **Open CSV:** Load an existing expense CSV file from disk.
- **Save As CSV:** Export your current expenses to a new CSV file and set it as the active file.

---

## Data Storage Format

Expenses are stored in a UTF-8 encoded CSV file (`expenses.csv` by default) with the following schema:

| Column | Type | Format / Notes | Example |
| :--- | :--- | :--- | :--- |
| `date` | String | `YYYY-MM-DD` | `2026-12-22` |
| `category` | String | Non-empty text | `Food` |
| `description` | String | Free text (defaults to `-` if blank) | `Lunch` |
| `amount` | Float | Rounded to 2 decimal places | `250.0` |

**Sample `expenses.csv`:**
```csv
date,category,description,amount
2026-12-22,Food,Lunch,250.0
2026-12-22,Transport,Bus fare,40.0
2026-12-21,Bills,Internet bill,799.0
```

---

## Module Reference

### `expense_manager.py`
| Function | Description |
| :--- | :--- |
| `load_expenses(filename)` | Reads rows from the CSV file and returns a list of expense dictionaries. |
| `save_expenses(expenses, filename)` | Writes the list of expense dictionaries to the specified CSV file. |
| `add_expense(expenses, amount, category, description, date_str, filename)` | Validates input, appends a new entry, saves to CSV, and returns the created record. |
| `filter_by_category(expenses, category)` | Returns expenses matching the given category (case-insensitive). |
| `filter_by_date_range(expenses, start_date, end_date)` | Returns expenses within the inclusive `start_date` and `end_date` bounds. |
| `get_monthly_summary(expenses, month)` | Groups monthly totals by category via `defaultdict` and returns `(grand_total, summary_list)`. |
| `get_categories(expenses)` | Returns a sorted list of unique categories present in the dataset. |

---

## Troubleshooting

- **`ModuleNotFoundError: No module named 'expense_manager'`**: Ensure you run `python main.py` from inside the folder that contains both `main.py` and `expense_manager.py`.
- **Pie chart not showing**: Verify `matplotlib` is installed in the same Python environment you use to run `main.py` (`pip install matplotlib`).
- **Date format errors**: Always enter dates as `YYYY-MM-DD` (e.g., `2026-12-22`) and months as `YYYY-MM` (e.g., `2026-12`).

---

## Future Enhancements
- Edit and delete selected expense rows directly from the table.
- Support JSON import/export alongside CSV.
- Add monthly budget limits with visual alerts when spending exceeds thresholds.
- Add column-header sorting and search by description keyword.

---

## License
This project is open-source and available under the [MIT License](LICENSE).