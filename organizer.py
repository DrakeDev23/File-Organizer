#!/usr/bin/env python3
import os
import shutil
import argparse
import sys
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

DEFAULT_TARGET = Path.home() / "Downloads"
BANNER = r"""
  ___  ____   ____    _    _   _ ___ ______ _____ ____
 / _ \|  _ \ / ___|  / \  | \ | |_ _|__  /| ____|  _ \
| | | | |_) | |  _  / _ \ |  \| || |  / / |  _| | |_) |
| |_| |  _ <| |_| |/ ___ \| |\  || | / /_ | |___|  _ <
 \___/|_| \_\\____/_/   \_\_| \_|___/____|_____|_| \_\
                                                     -Drake
"""

XDG_CATEGORY_MAP = {
    "Pictures": "XDG_PICTURES_DIR",
    "Videos": "XDG_VIDEOS_DIR",
    "Music": "XDG_MUSIC_DIR",
    "Documents": "XDG_DOCUMENTS_DIR",
    "Downloads": "XDG_DOWNLOAD_DIR",
    "Desktop": "XDG_DESKTOP_DIR",
}


def _resolve_xdg_dir(env_key: str, fallback: Path) -> Path:
    val = os.environ.get(env_key)
    if val:
        val = val.strip().strip('"').replace('$HOME', str(Path.home()))
        return Path(val).expanduser()

    cfg = Path.home() / ".config" / "user-dirs.dirs"
    if cfg.exists():
        for line in cfg.read_text().splitlines():
            if line.strip().startswith(env_key):
                parts = line.split('=', 1)[1].strip().strip('"').replace('$HOME', str(Path.home()))
                return Path(parts).expanduser()

    return fallback



def get_category(file_extension: str) -> str:
    """Return the folder category for a given file extension"""
    ext = file_extension.lower()
    for category, extensions in FILE_CATEGORIES.items():
        if ext in extensions:
            return category
    return "Others"


def get_file_extension(path: Path) -> str:
    """Return the best extension match, including common compound archives."""
    name = path.name.lower()
    for extensions in FILE_CATEGORIES.values():
        for extension in extensions:
            if name.endswith(extension):
                return extension
    return path.suffix


def format_count(count: int, singular: str, plural: str | None = None) -> str:
    word = singular if count == 1 else plural or f"{singular}s"
    return f"{count} {word}"


def prompt_yes_no(question: str, default: bool = False) -> bool:
    suffix = "[Y/n]" if default else "[y/N]"
    answer = input(f"{question} {suffix} ").strip().lower()
    if not answer:
        return default
    return answer in {"y", "yes"}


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
    skipped = 0

    print(f"\n{'[DRY RUN] ' if dry_run else ''}Organizing: {target_path}\n")
    print("-" * 50)

    for item in sorted(target_path.iterdir()):
        if item.is_dir():
            skipped += 1
            continue
        if item.name.startswith("."):
            skipped += 1
            continue
        if item.name == Path(__file__).name:
            skipped += 1
            continue

        category = get_category(get_file_extension(item))
        name_lower = item.name.lower()
        if name_lower.startswith('!') or name_lower.startswith('important') or 'important' in name_lower:
            category = "Important"
        if category == "Important":
            dest_folder = Path.home() / "Important"
        elif category in XDG_CATEGORY_MAP:
            xdg_key = XDG_CATEGORY_MAP[category]
            user_dir = _resolve_xdg_dir(xdg_key, Path.home() / category)
            dest_folder = user_dir.resolve()
        else:
            dest_folder = target_path / category

        if not dry_run:
            dest_folder.mkdir(parents=True, exist_ok=True)

        dest_file = dest_folder / item.name

        if dest_file.exists():
            stem = item.stem
            suffix = item.suffix
            counter = 1
            while dest_file.exists():
                dest_file = dest_folder / f"{stem}_{counter}{suffix}"
                counter += 1

        action = "Would move" if dry_run else "Moving"
        print(f"  {action}: {item.name}  ->  {category}/")

        if not dry_run:
            shutil.move(str(item), str(dest_file))

        summary.setdefault(category, []).append(item.name)

    print("-" * 50)
    print("\nSummary:")
    if summary:
        for cat, files in sorted(summary.items()):
            print(f"  {cat}: {format_count(len(files), 'file')}")
    else:
        print("No files to organize")

    if skipped:
        print(f"\nSkipped {format_count(skipped, 'folder/hidden item', 'folders/hidden items')}")

    total = sum(len(f) for f in summary.values())
    print(f"\n{'Would move' if dry_run else 'Moved'} {format_count(total, 'file')} total")
    if dry_run:
        print("\nPreview complete. No files were moved.")
    else:
        print("\nDone. Your folder is tidy now.")

    return summary


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Tidy a folder by moving files into Pictures, Documents, Videos, and other useful folders.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument(
        "folder",
        nargs="?",
        default=str(DEFAULT_TARGET),
        help="folder to organize",
    )
    parser.add_argument(
        "--apply",
        action="store_true",
        help="move files without asking for confirmation",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="preview what would happen and do not move files",
    )
    parser.add_argument(
        "--yes",
        action="store_true",
        help="same as --apply",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    folder = Path(os.path.expanduser(args.folder))
    should_apply = args.apply or args.yes
    print(BANNER)

    try:
        if args.dry_run:
            organize_folder(str(folder), dry_run=True)
            return 0

        if should_apply:
            organize_folder(str(folder), dry_run=False)
            return 0

        preview = organize_folder(str(folder), dry_run=True)
        total = sum(len(files) for files in preview.values())
        if total == 0:
            return 0

        if sys.stdin.isatty() and prompt_yes_no("\nMove these files now?"):
            organize_folder(str(folder), dry_run=False)
        else:
            print("\nNothing was moved. Run again with --apply when you are ready.")
        return 0
    except (FileNotFoundError, NotADirectoryError) as e:
        print(f"Error: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
