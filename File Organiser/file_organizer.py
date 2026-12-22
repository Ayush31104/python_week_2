import argparse
import logging
import os
import shutil
from collections import Counter
from pathlib import Path
from typing import Dict, List, Optional

# 1. Category dictionary mapping folder names to file extensions
DEFAULT_CATEGORIES: Dict[str, List[str]] = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".tiff", ".ico"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt", ".xls", ".xlsx", ".csv", ".ppt", ".pptx", ".md"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv", ".webm"],
    "Music": [".mp3", ".wav", ".flac", ".aac", ".ogg", ".wma", ".m4a"],
    "Code": [".py", ".js", ".ts", ".html", ".css", ".java", ".c", ".cpp", ".h", ".cs", ".go", ".rs", ".php", ".rb", ".sh", ".json", ".yaml", ".yml", ".xml", ".sql"],
}

LOG_FILENAME = "organizer.log"


def setup_logging(log_file: Path) -> None:
    """Configure logging to write to both organizer.log and the console."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        handlers=[
            logging.FileHandler(log_file, encoding="utf-8"),
            logging.StreamHandler(),
        ],
    )


def get_category(extension: str, categories: Dict[str, List[str]]) -> str:
    """3. Determine target folder for a file based on its extension."""
    ext_lower = extension.lower()
    for category, extensions in categories.items():
        if ext_lower in extensions:
            return category
    return "Others"


def get_unique_destination(dest_dir: Path, filename: str) -> Path:
    """5. Handle duplicate filenames by appending a counter (e.g., file_1.txt)."""
    candidate = dest_dir / filename
    if not candidate.exists():
        return candidate

    stem = candidate.stem
    suffix = candidate.suffix
    counter = 1

    while True:
        new_name = f"{stem}_{counter}{suffix}"
        candidate = dest_dir / new_name
        if not candidate.exists():
            return candidate
        counter += 1


def is_hidden(path: Path) -> bool:
    """Check if a file is hidden (Unix dotfile)."""
    return path.name.startswith(".")


def organize_directory(
    source_dir: Path,
    dry_run: bool = False,
    categories: Optional[Dict[str, List[str]]] = None,
) -> None:
    """Scan the source directory and organize files into categorized subfolders."""
    if categories is None:
        categories = DEFAULT_CATEGORIES

    if not source_dir.exists() or not source_dir.is_dir():
        logging.error(f"Source directory does not exist or is not a directory: {source_dir}")
        return

    log_path = source_dir / LOG_FILENAME
    setup_logging(log_path)

    mode_label = "DRY-RUN" if dry_run else "LIVE"
    logging.info(f"--- Starting file organization [{mode_label}] in: {source_dir.resolve()} ---")

    moved_counts: Counter = Counter()
    skipped_count = 0
    error_count = 0
    total_processed = 0

    # 2. Iterate over top-level items in the source directory (skipping subdirectories)
    for item in source_dir.iterdir():
        # Skip subdirectories
        if item.is_dir():
            continue

        # Skip hidden files and the log file itself
        if is_hidden(item) or item.resolve() == log_path.resolve():
            logging.info(f"SKIPPED (hidden/log): {item.name}")
            skipped_count += 1
            continue

        category = get_category(item.suffix, categories)
        target_dir = source_dir / category

        # 4. Create target folder if it does not exist (skip creation in dry-run mode)
        if not dry_run:
            os.makedirs(target_dir, exist_ok=True)

        # 5. Resolve duplicate filenames
        destination = get_unique_destination(target_dir, item.name)
        is_renamed = destination.name != item.name

        try:
            if dry_run:
                rename_note = f" (renamed from '{item.name}')" if is_renamed else ""
                logging.info(f"[DRY-RUN] Would move: '{item.name}' -> '{category}/{destination.name}'{rename_note}")
            else:
                # 6. Move file
                shutil.move(str(item), str(destination))
                rename_note = f" (renamed from '{item.name}')" if is_renamed else ""
                logging.info(f"MOVED: '{item.name}' -> '{category}/{destination.name}'{rename_note}")

            moved_counts[category] += 1
            total_processed += 1

        except Exception as exc:
            logging.error(f"ERROR moving '{item.name}': {exc}")
            error_count += 1

    # 10. Print summary report
    print("\n" + "=" * 45)
    print(f"       ORGANIZATION SUMMARY ({mode_label})")
    print("=" * 45)
    print(f"Source directory : {source_dir.resolve()}")
    print(f"Log file         : {log_path.resolve()}")
    print("-" * 45)
    if moved_counts:
        for category in sorted(moved_counts.keys()):
            print(f"  {category:<12}: {moved_counts[category]} file(s)")
    else:
        print("  No files to move.")
    print("-" * 45)
    print(f"Total processed  : {total_processed}")
    print(f"Total skipped    : {skipped_count}")
    print(f"Total errors     : {error_count}")
    print("=" * 45 + "\n")

    logging.info(
        f"--- Finished [{mode_label}]: {total_processed} processed, "
        f"{skipped_count} skipped, {error_count} errors ---"
    )


def main() -> None:
    # 8. CLI argument parsing with --dry-run flag
    parser = argparse.ArgumentParser(
        description="Organize a cluttered directory into categorized subfolders based on file extensions."
    )
    parser.add_argument(
        "source",
        type=Path,
        help="Path to the directory you want to organize.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview file movements without actually creating folders or moving files.",
    )

    args = parser.parse_args()
    organize_directory(source_dir=args.source, dry_run=args.dry_run)


if __name__ == "__main__":
    main()