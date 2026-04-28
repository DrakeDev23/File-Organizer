# File Organizer (Python)

A simple and efficient Python script that automatically organizes files in a folder into categorized subfolders such as Pictures, Videos, Documents, Code, Archives, and more.

---

## Features

- Automatically sorts files by type
- Smart categorization (images, videos, code, etc.)
- Dry-run mode to preview changes before applying
- Handles duplicate filenames safely
- Lightweight and fast
- Works on Linux, Windows, and macOS

---

## Categories

Files are sorted into the following folders:

- Pictures
- Videos
- Music
- Documents
- Archives
- Code
- Executables
- Fonts
- Others

---

## Requirements

- Python 3.x installed

Check your Python version:

```bash
python --version
Installation and Usage

Clone the repository and navigate into it:

git clone https://github.com/YOUR_USERNAME/file-organizer.git
cd file-organizer

Run the script in the current directory:

python organizer.py

Run the script on a specific folder:

python organizer.py /path/to/folder

Example:

python organizer.py ~/Downloads

Preview changes without moving files (dry run):

python organizer.py ~/Downloads --dry-run

Optional (Linux): make the script executable:

chmod +x organizer.py
./organizer.py ~/Downloads

Notes
Hidden files are ignored
Subfolders are skipped
Duplicate filenames are automatically renamed
