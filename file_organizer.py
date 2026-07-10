"""
File Organizer
---------------
Scans a selected folder and automatically organizes files into
category sub-folders (Images, PDFs, Videos, Documents, Audio,
Archives, Code, Others) based on file extension.

Usage:
    python3 file_organizer.py
    (You'll be prompted to enter the folder path to organize.)

    Or pass the folder path as a command-line argument:
    python3 file_organizer.py /path/to/folder
"""

import os
import shutil
import sys
from collections import defaultdict

# Mapping of category -> list of file extensions (lowercase, with dot)
CATEGORY_EXTENSIONS = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".tiff", ".ico"],
    "PDFs": [".pdf"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi", ".wmv", ".flv", ".webm", ".m4v"],
    "Documents": [".doc", ".docx", ".txt", ".odt", ".rtf", ".xls", ".xlsx",
                  ".ppt", ".pptx", ".csv"],
    "Audio": [".mp3", ".wav", ".flac", ".aac", ".ogg", ".m4a", ".wma"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz", ".bz2"],
    "Code": [".py", ".js", ".html", ".css", ".java", ".c", ".cpp", ".json",
             ".xml", ".sh", ".ipynb"],
}

OTHERS_FOLDER = "Others"


def build_extension_map():
    """Build a reverse lookup: extension -> category name."""
    ext_map = {}
    for category, extensions in CATEGORY_EXTENSIONS.items():
        for ext in extensions:
            ext_map[ext] = category
    return ext_map


def get_category_for_file(filename, ext_map):
    """Return the category folder name for a given filename."""
    _, ext = os.path.splitext(filename)
    ext = ext.lower()
    return ext_map.get(ext, OTHERS_FOLDER)


def get_unique_destination(destination_folder, filename):
    """
    Return a destination path that won't overwrite an existing file.
    If 'photo.jpg' exists, tries 'photo (1).jpg', 'photo (2).jpg', etc.
    """
    base_name, ext = os.path.splitext(filename)
    destination = os.path.join(destination_folder, filename)
    counter = 1

    while os.path.exists(destination):
        new_filename = f"{base_name} ({counter}){ext}"
        destination = os.path.join(destination_folder, new_filename)
        counter += 1

    return destination


def organize_folder(folder_path):
    """
    Scan the given folder, move files into category sub-folders,
    and return a summary dictionary of {category: count}.
    """
    if not os.path.isdir(folder_path):
        print(f"Error: '{folder_path}' is not a valid directory.")
        return None

    ext_map = build_extension_map()
    summary = defaultdict(int)
    moved_files = []
    skipped_files = []

    # Known category/organizer folder names to avoid re-organizing them
    known_folders = set(CATEGORY_EXTENSIONS.keys()) | {OTHERS_FOLDER}

    # Only look at top-level entries (not recursive) to avoid touching
    # files already organized into category sub-folders.
    entries = os.listdir(folder_path)

    for entry in entries:
        entry_path = os.path.join(folder_path, entry)

        # Skip directories (including our own category folders)
        if os.path.isdir(entry_path):
            continue

        # Skip hidden/system files like .DS_Store
        if entry.startswith("."):
            skipped_files.append(entry)
            continue

        category = get_category_for_file(entry, ext_map)
        category_folder = os.path.join(folder_path, category)

        # Create the category folder if it doesn't exist
        os.makedirs(category_folder, exist_ok=True)

        destination_path = get_unique_destination(category_folder, entry)

        try:
            shutil.move(entry_path, destination_path)
            summary[category] += 1
            moved_files.append((entry, category))
        except (shutil.Error, OSError) as e:
            print(f"Warning: Could not move '{entry}': {e}")
            skipped_files.append(entry)

    return summary, moved_files, skipped_files


def print_summary(summary, moved_files, skipped_files):
    """Print a nicely formatted summary of the organization results."""
    print("\n===== Organization Summary =====")

    if not moved_files:
        print("No files were moved. The folder may already be organized, "
              "or it contains no files.")
    else:
        total = sum(summary.values())
        print(f"Total files moved: {total}\n")
        for category, count in sorted(summary.items()):
            print(f"  {category:<12}: {count} file(s)")

        print("\n--- Details ---")
        for filename, category in moved_files:
            print(f"  '{filename}' -> {category}/")

    if skipped_files:
        print(f"\nSkipped {len(skipped_files)} item(s) (hidden files or errors):")
        for f in skipped_files:
            print(f"  - {f}")

    print("=================================\n")


def main():
    print("===== File Organizer =====\n")

    if len(sys.argv) > 1:
        folder_path = sys.argv[1]
    else:
        folder_path = input("Enter the path of the folder to organize: ").strip()

    # Expand ~ to home directory and resolve relative paths
    folder_path = os.path.abspath(os.path.expanduser(folder_path))

    if not os.path.exists(folder_path):
        print(f"Error: The path '{folder_path}' does not exist.")
        return

    confirm = input(
        f"This will organize files in:\n  {folder_path}\nProceed? (y/n): "
    ).strip().lower()

    if confirm != "y":
        print("Operation cancelled.")
        return

    result = organize_folder(folder_path)

    if result is not None:
        summary, moved_files, skipped_files = result
        print_summary(summary, moved_files, skipped_files)


if __name__ == "__main__":
    main()
