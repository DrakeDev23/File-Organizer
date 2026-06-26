```text
  ___  ____   ____    _    _   _ ___ ______ _____ ____
 / _ \|  _ \ / ___|  / \  | \ | |_ _|__  /| ____|  _ \
| | | | |_) | |  _  / _ \ |  \| || |  / / |  _| | |_) |
| |_| |  _ <| |_| |/ ___ \| |\  || | / /_ | |___|  _ <
 \___/|_| \_\\____/_/   \_\_| \_|___/____|_____|_| \_\
                                                     -Drake
```

# File Organizer

A small Python script that tidies a messy folder by moving files into helpful
folders like `Pictures`, `Documents`, `Videos`, `Music`, `Archives`, `Code`,
`Executables`, `Fonts`, and `Others`.

## Quick Start

Run this in your terminal from the project folder:

```bash
cd /path/to/FileOrganizer
```

Preview what would happen:

```bash
python organizer.py
```

By default, this previews your `Downloads` folder and does not move anything.
If the preview looks good, the script will ask if you want to move the files.

Organize a specific folder:

```bash
python organizer.py ~/Desktop
```

Move files immediately:

```bash
python organizer.py ~/Downloads --apply
```

Only preview, never move:

```bash
python organizer.py ~/Downloads --dry-run
```

## Notes

- Existing files are not overwritten. If a name already exists, the moved file
  gets a number added to it.
- Hidden files and folders are skipped.
- The script uses only Python's standard library, so there is nothing to
  install.

## Help

```bash
python organizer.py --help
```
