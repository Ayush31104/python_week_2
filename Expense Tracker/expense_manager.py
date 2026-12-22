import csv
import os
from collections import defaultdict
from dataclasses import dataclass, asdict
from datetime import datetime
from typing import List, Dict, Tuple, Optional

DEFAULT_CSV_FILE = "expenses.csv"
FIELDNAMES = ["date", "category", "description", "amount"]


@dataclass
class Expense:
    """Data model representing a single expense entry."""
    date: str          # Format: YYYY-MM-DD
    category: str
    description: str
    amount: float

    def to_dict(self) -> Dict[str, str]:
        return {
            "date": self.date,
            "category": self.category,
            "description": self.description,
            "amount": f"{self.amount:.2f}",
        }


def validate_date(date_str: str) -> str:
    """Validates and normalizes a date string to YYYY-MM-DD."""
    date_str = date_str.strip()
    try:
        dt = datetime.strptime(date_str, "%Y-%m-%d")
        return dt.strftime("%Y-%m-%d")
    except ValueError:
        raise ValueError("Date must be in YYYY-MM-DD format (e.g., 2026-12-21).")


def load_expenses(filename: str = DEFAULT_CSV_FILE) -> List[Expense]:
    """Loads expenses from a CSV file. Returns an empty list if file doesn't exist."""
    expenses: List[Expense] = []
    if not os.path.exists(filename):
        return expenses

    with open(filename, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                expenses.append(
                    Expense(
                        date=row["date"].strip(),
                        category=row["category"].strip(),
                        description=row["description"].strip(),
                        amount=float(row["amount"]),
                    )
                )
            except (KeyError, ValueError):
                # Skip malformed rows safely
                continue
    return expenses


def save_expenses(expenses: List[Expense], filename: str = DEFAULT_CSV_FILE) -> None:
    """Saves a list of Expense objects to a CSV file."""
    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        for exp in expenses:
            writer.writerow(exp.to_dict())


def add_expense(
    expenses: List[Expense],
    amount_str: str,
    category: str,
    description: str,
    date_str: str,
    filename: str = DEFAULT_CSV_FILE,
) -> Expense:
    """Validates input, appends a new Expense, and saves to CSV."""
    try:
        amount = float(amount_str.strip())
    except ValueError:
        raise ValueError("Amount must be a valid number.")

    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")

    category = category.strip()
    if not category:
        raise ValueError("Category cannot be empty.")

    description = description.strip() or "No description"
    valid_date = validate_date(date_str)

    new_expense = Expense(
        date=valid_date,
        category=category,
        description=description,
        amount=amount,
    )
    expenses.append(new_expense)
    save_expenses(expenses, filename)
    return new_expense


def view_expenses_formatted(expenses: List[Expense]) -> str:
    """Returns a manually formatted tabulated string of expenses (for export/console)."""
    if not expenses:
        return "No expenses found."

    header = f"{'Date':<12} | {'Category':<15} | {'Description':<30} | {'Amount':>10}"
    separator = "-" * len(header)
    lines = [header, separator]
    for exp in expenses:
        lines.append(
            f"{exp.date:<12} | {exp.category:<15} | {exp.description:<30} | {exp.amount:>10.2f}"
        )
    lines.append(separator)
    total = sum(e.amount for e in expenses)
    lines.append(f"{'TOTAL':<63} | {total:>10.2f}")
    return "\n".join(lines)


def filter_by_category(expenses: List[Expense], category: str) -> List[Expense]:
    """Filters expenses matching the given category (case-insensitive)."""
    cat = category.strip().lower()
    if not cat or cat == "all":
        return list(expenses)
    return [exp for exp in expenses if exp.category.lower() == cat]


def filter_by_date_range(
    expenses: List[Expense],
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
) -> List[Expense]:
    """Filters expenses within an inclusive start_date and end_date (YYYY-MM-DD)."""
    filtered = list(expenses)

    if start_date and start_date.strip():
        s_date = validate_date(start_date)
        filtered = [exp for exp in filtered if exp.date >= s_date]

    if end_date and end_date.strip():
        e_date = validate_date(end_date)
        filtered = [exp for exp in filtered if exp.date <= e_date]

    return filtered


def get_monthly_summary(
    expenses: List[Expense], month_str: str
) -> Tuple[float, Dict[str, Tuple[float, float]]]:
    """
    Computes total spending and per-category breakdown for a given month (YYYY-MM).
    Uses collections.defaultdict to group totals by category.

    Returns:
        (total_spending, {category: (category_total, percentage)})
    """
    month_str = month_str.strip()
    try:
        datetime.strptime(month_str, "%Y-%m")
    except ValueError:
        raise ValueError("Month must be in YYYY-MM format (e.g., 2026-12).")

    category_totals: Dict[str, float] = defaultdict(float)
    total_spending = 0.0

    for exp in expenses:
        if exp.date.startswith(month_str):
            category_totals[exp.category] += exp.amount
            total_spending += exp.amount

    breakdown: Dict[str, Tuple[float, float]] = {}
    for cat, cat_total in sorted(category_totals.items(), key=lambda x: x[1], reverse=True):
        percentage = (cat_total / total_spending * 100.0) if total_spending > 0 else 0.0
        breakdown[cat] = (cat_total, percentage)

    return total_spending, breakdown


def get_unique_categories(expenses: List[Expense]) -> List[str]:
    """Returns a sorted list of unique categories present in expenses."""
    return sorted({exp.category for exp in expenses})