# File Organizer

A Python command-line tool that automatically scans a folder and organizes its files into category sub-folders (Images, PDFs, Videos, Documents, Audio, Archives, Code, and Others) based on file extension.

## Features

- **Automatic Categorization** — Sorts files by extension into logical folders
- **Auto-Creates Folders** — Creates category folders if they don't already exist
- **Safe & Non-Destructive** — Renames duplicate files instead of overwriting them (e.g. `photo (1).jpg`)
- **Idempotent** — Running it multiple times on the same folder won't re-organize already-sorted files
- **Detailed Summary** — Prints a full report of what was moved and where
- **Skips Hidden Files** — Ignores system files like `.DS_Store`

## Categories

| Category | Example Extensions |
|---|---|
| Images | .jpg, .png, .gif, .svg, .webp |
| PDFs | .pdf |
| Videos | .mp4, .mkv, .mov, .avi |
| Documents | .doc, .docx, .txt, .xlsx, .csv |
| Audio | .mp3, .wav, .flac |
| Archives | .zip, .rar, .7z |
| Code | .py, .js, .html, .css, .json |
| Others | Anything not listed above |

## Tech Stack

- Python 3 (standard library only — `os`, `shutil`, `sys`, `collections`)
- No external dependencies

## How to Run

```bash
git clone https://github.com/<your-username>/file-organizer.git
cd file-organizer
python3 file_organizer.py
```

You'll be prompted to enter the path of the folder you want to organize, and asked to confirm before anything is moved.

Or pass the folder path directly as an argument:

```bash
python3 file_organizer.py /path/to/folder
```

## Example Output

```
===== Organization Summary =====
Total files moved: 8

  Archives    : 1 file(s)
  Audio       : 1 file(s)
  Code        : 1 file(s)
  Documents   : 1 file(s)
  Images      : 1 file(s)
  Others      : 1 file(s)
  PDFs        : 1 file(s)
  Videos      : 1 file(s)
```

## Possible Future Improvements

- Add a `--dry-run` flag to preview changes without moving files
- Support recursive organization of sub-folders
- Add a GUI using Tkinter
- Let users customize category/extension mappings via a config file

## License

This project is open source and available under the [MIT License](LICENSE).
