import os
import shutil
from pathlib import Path

FILE_CATEGORIES = {
    "Pictures": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".tif",
                 ".webp", ".svg", ".ico", ".heic", ".raw", ".cr2", ".nef"],
    "Videos":   [".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv", ".webm",
                 ".m4v", ".mpeg", ".mpg", ".3gp"],
    "Music":    [".mp3", ".wav", ".flac", ".aac", ".ogg", ".wma", ".m4a",
                 ".opus", ".aiff"],
    "Documents":[".txt", ".pdf", ".doc", ".docx", ".odt", ".rtf", ".md",
                 ".csv", ".xls", ".xlsx", ".ppt", ".pptx", ".pages",
                 ".numbers", ".key"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".xz",
                 ".tar.gz", ".tar.bz2"],
    "Code":     [".py", ".js", ".ts", ".html", ".css", ".java", ".c", ".cpp",
                 ".h", ".cs", ".php", ".rb", ".go", ".rs", ".swift", ".kt",
                 ".sh", ".bat", ".ps1", ".sql", ".json", ".xml", ".yaml",
                 ".yml", ".toml", ".ini", ".cfg"],
    "Executables": [".exe", ".msi", ".dmg", ".pkg", ".deb", ".rpm", ".appimage"],
    "Fonts":    [".ttf", ".otf", ".woff", ".woff2", ".eot"],
}

def get_category(file_extension: str) -> str:
    """Return the folder category for a given file extension"""
    ext = file_extension.lower()
    for category, extensions in FILE_CATEGORIES.items():
        if ext in extensions:
            return category
    return "Others"


def organize_folder(target_dir: str, dry_run: bool = False) -> dict:
    """
    Organize files in target dir into categorized subfolders

    Args:
        target_dir: Path to the folder you want to organize
        dry_run:    If True, only prints what WOULD happen  no files are moved

    Returns:
        A summary dict { category: [list of moved filenames] }
    """
    target_path = Path(target_dir).resolve()

    if not target_path.exists():
        raise FileNotFoundError(f"Directory not found: {target_path}")
    if not target_path.is_dir():
        raise NotADirectoryError(f"Not a directory: {target_path}")

    summary = {}
    skipped = []

    print(f"\n{'[DRY RUN] ' if dry_run else ''}Organizing: {target_path}\n")
    print("-" * 50)

    for item in sorted(target_path.iterdir()):
        if item.is_dir():
            continue
        if item.name.startswith("."):
            continue
        if item.name == Path(__file__).name:
            continue

        category = get_category(item.suffix)
        dest_folder = target_path / category

        if not dry_run:
            dest_folder.mkdir(exist_ok=True)

        dest_file = dest_folder / item.name

        if dest_file.exists():
            stem = item.stem
            suffix = item.suffix
            counter = 1
            while dest_file.exists():
                dest_file = dest_folder / f"{stem}_{counter}{suffix}"
                counter += 1

        action = "Would move" if dry_run else "Moving"
        print(f"  {action}: {item.name}  →  {category}/")

        if not dry_run:
            shutil.move(str(item), str(dest_file))

        summary.setdefault(category, []).append(item.name)

    print("-" * 50)
    print("\nSummary:")
    if summary:
        for cat, files in sorted(summary.items()):
            print(f"{cat}: {len(files)} file(s)")
    else:
        print("No files to organize")

    if skipped:
        print(f"\nSkipped: {len(skipped)} item(s)")

    total = sum(len(f) for f in summary.values())
    print(f"\n{'Would move' if dry_run else 'Moved'} {total} file(s) total")
    if dry_run:
        print("\nDry run complete no files were actually moved")
    else:
        print("\nDone!")

    return summary


if __name__ == "__main__":
    import sys

    args = sys.argv[1:]
    dry_run = "--dry-run" in args
    args = [a for a in args if a != "--dry-run"]

    folder = args[0] if args else "."

    try:
        organize_folder(folder, dry_run=dry_run)
    except (FileNotFoundError, NotADirectoryError) as e:
        print(f"Error: {e}")
        sys.exit(1)