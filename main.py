import argparse
import shutil
from pathlib import Path

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp"},
    "Documents": {".pdf", ".docx", ".txt", ".rtf"},
    "Spreadsheets": {".csv", ".xlsx", ".xls"},
    "Videos": {".mp4", ".mkv", ".mov"},
    "Audio": {".mp3", ".wav", ".flac"},
    "Archives": {".zip", ".rar", ".7z"},
    "Code": {".py", ".java", ".cpp", ".html", ".css", ".js"},
}

def category_for(path):
    for category, extensions in CATEGORIES.items():
        if path.suffix.lower() in extensions:
            return category
    return "Others"

def organize(folder, apply=False):
    folder = Path(folder).expanduser()
    if not folder.is_dir():
        raise NotADirectoryError(folder)
    files = [p for p in folder.iterdir() if p.is_file()]
    for source in sorted(files):
        target_dir = folder / category_for(source)
        target = target_dir / source.name
        number = 1
        while target.exists():
            target = target_dir / f"{source.stem}_{number}{source.suffix}"
            number += 1
        print(f"{'Move' if apply else 'Preview'}: {source.name} -> {target.relative_to(folder)}")
        if apply:
            target_dir.mkdir(exist_ok=True)
            shutil.move(str(source), str(target))
    if not apply:
        print("Preview only. Add --apply to move files.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Organize files by extension.")
    parser.add_argument("folder", help="Folder to organize")
    parser.add_argument("--apply", action="store_true", help="Perform file moves")
    args = parser.parse_args()
    organize(args.folder, args.apply)
