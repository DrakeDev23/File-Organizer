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

## Requirements

- **Python 3.10 or newer** — that's it! This script uses only the Python standard
  library, so there is nothing to install with pip.

## Getting Started

### With Git

```bash
git clone https://github.com/DrakeDev23/File-Organizer.git
cd File-Organizer
```

### Without Git

No git? No problem. Pick whichever option works for you:

1. **Download ZIP** — Go to the
   [repository page](https://github.com/DrakeDev23/File-Organizer), click the
   green **Code** button, then click **Download ZIP**. Unzip and you are ready.

2. **Download the script directly** — You only need one file:

   Linux / macOS:
   ```bash
   curl -O https://raw.githubusercontent.com/DrakeDev23/File-Organizer/main/organizer.py
   ```

   Windows (PowerShell):
   ```powershell
   Invoke-WebRequest -Uri "https://raw.githubusercontent.com/DrakeDev23/File-Organizer/main/organizer.py" -OutFile "organizer.py"
   ```

3. **Copy-paste** — Open `organizer.py` on GitHub, click **Raw**, select all,
   and paste into a new file on your machine.

## Quick Start

Run this in your terminal from the project folder:

```bash
cd /path/to/File-Organizer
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
