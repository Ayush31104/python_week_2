# File Organizer

A lightweight, configurable Python utility that automatically organizes a cluttered directory by sorting files into categorized subfolders based on their file extensions. Built entirely with the Python standard library—no external dependencies required.

## Features

- **Automatic Categorization:** Sorts files into `Images`, `Documents`, `Videos`, `Music`, `Code`, and `Others`.
- **Safe Duplicate Handling:** Prevents overwriting by automatically appending a counter to duplicate filenames (e.g., `report_1.pdf`, `report_2.pdf`).
- **Dry-Run Mode:** Preview all proposed file movements with the `--dry-run` flag before making any actual changes.
- **Smart Filtering:** Automatically skips subdirectories, hidden files (dotfiles), and its own log file.
- **Detailed Logging:** Records every action, skip, and error with timestamps in `organizer.log` inside the target directory.
- **Summary Report:** Displays a clean breakdown of processed, skipped, and errored files after each run.

## Requirements

- **Python 3.6+**
- Standard library modules only (`argparse`, `collections`, `logging`, `os`, `pathlib`, `shutil`, `typing`).

## Installation

1. Clone this repository or download `file_organizer.py` to your local machine.
2. Verify Python is installed:
   ```bash
   python --version
   ```

## Usage

Open your terminal or Command Prompt, navigate to the folder containing `file_organizer.py`, and run:

### 1. Preview Changes (Dry-Run Mode)
Always recommended before organizing a folder for the first time:
```bash
python file_organizer.py "/path/to/your/folder" --dry-run
```

### 2. Organize Files (Live Mode)
Remove `--dry-run` to create subfolders and move the files:
```bash
python file_organizer.py "/path/to/your/folder"
```

### Examples

- **Organize a folder with spaces in its path (always use double quotes):**
  ```cmd
  python file_organizer.py "C:\Users\YourName\Downloads" --dry-run
  ```
- **Organize a subfolder inside your current directory:**
  ```bash
  python file_organizer.py "Demo Run" --dry-run
  ```
- **Organize the current directory:**
  ```bash
  python file_organizer.py .
  ```
- **On macOS/Linux**, use `python3` if `python` is not mapped:
  ```bash
  python3 file_organizer.py ~/Downloads --dry-run
  ```

## Default Categories

| Category | File Extensions |
| :--- | :--- |
| **Images** | `.jpg`, `.jpeg`, `.png`, `.gif`, `.bmp`, `.svg`, `.webp`, `.tiff`, `.ico` |
| **Documents** | `.pdf`, `.doc`, `.docx`, `.txt`, `.rtf`, `.odt`, `.xls`, `.xlsx`, `.csv`, `.ppt`, `.pptx`, `.md` |
| **Videos** | `.mp4`, `.mkv`, `.avi`, `.mov`, `.wmv`, `.flv`, `.webm` |
| **Music** | `.mp3`, `.wav`, `.flac`, `.aac`, `.ogg`, `.wma`, `.m4a` |
| **Code** | `.py`, `.js`, `.ts`, `.html`, `.css`, `.java`, `.c`, `.cpp`, `.h`, `.cs`, `.go`, `.rs`, `.php`, `.rb`, `.sh`, `.json`, `.yaml`, `.yml`, `.xml`, `.sql` |
| **Others** | Any file extension not listed above |

## Configuration

To add custom categories or file extensions, edit the `DEFAULT_CATEGORIES` dictionary at the top of `file_organizer.py`:

```python
DEFAULT_CATEGORIES: Dict[str, List[str]] = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".svg", ".webp"],
    "Archives": [".zip", ".rar", ".tar", ".gz", ".7z"],  # Example custom category
    # ...
}
```

## Example Output

```text
=============================================
       ORGANIZATION SUMMARY (DRY-RUN)
=============================================
Source directory : C:\Users\YourName\Demo Run
Log file         : C:\Users\YourName\Demo Run\organizer.log
---------------------------------------------
  Code        : 1 file(s)
  Documents   : 2 file(s)
  Images      : 1 file(s)
  Music       : 1 file(s)
  Others      : 1 file(s)
  Videos      : 1 file(s)
---------------------------------------------
Total processed  : 7
Total skipped    : 1
Total errors     : 0
=============================================
```

## License

This project is open source and free to use for personal and educational purposes.