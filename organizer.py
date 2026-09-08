

from pathlib import Path
import shutil


FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"],
    "Videos": [".mp4", ".avi", ".mkv", ".mov", ".webm"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".xlsx", ".pptx"],
    "Audio": [".mp3", ".wav", ".flac", ".aac", ".ogg"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
}


CATEGORIES = list(FILE_TYPES.keys()) + ["Others"]


def get_category(file_path):
    """Return the category based on the file extension."""
    extension = file_path.suffix.lower()

    for category, extensions in FILE_TYPES.items():
        if extension in extensions:
            return category

    return "Others"


def get_unique_path(destination, filename):
    """Create a unique path without overwriting existing files."""
    file_path = destination / filename

    if not file_path.exists():
        return file_path

    stem = file_path.stem
    suffix = file_path.suffix
    counter = 1

    while True:
        new_path = destination / f"{stem}_{counter}{suffix}"

        if not new_path.exists():
            return new_path

        counter += 1


def organize_files(folder_path):
    """Organize files inside the selected folder."""
    folder = Path(folder_path)

    if not folder.exists():
        print("❌ Folder not found.")
        return

    if not folder.is_dir():
        print("❌ The provided path is not a folder.")
        return

    moved = 0
    skipped = 0

    for file_path in folder.iterdir():

        if not file_path.is_file():
            continue

        try:
            category = get_category(file_path)

            destination = folder / category
            destination.mkdir(exist_ok=True)

            new_path = get_unique_path(destination, file_path.name)

            shutil.move(str(file_path), str(new_path))

            print(f"✓ {file_path.name} → {category}/{new_path.name}")
            moved += 1

        except PermissionError:
            print(f"❌ Permission denied: {file_path.name}")
            skipped += 1

        except OSError as error:
            print(f"❌ Could not move {file_path.name}: {error}")
            skipped += 1

    print("\n" + "=" * 45)
    print("          ORGANIZATION COMPLETE")
    print("=" * 45)
    print(f"Files organized : {moved}")
    print(f"Files skipped   : {skipped}")
    print("=" * 45)


def main():
    print("=" * 45)
    print("       SMART FILE ORGANIZER")
    print("=" * 45)

    folder_path = input("\nEnter folder path: ").strip()

    organize_files(folder_path)


if __name__ == "__main__":
    main()