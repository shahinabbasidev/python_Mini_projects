# import module and global variable
from pathlib import Path
import shutil

base_dir = Path(r"C:\Users\Rasaneh\OneDrive\Desktop")
target_dir = base_dir / "sorted"

# declare categories and extensions
FILE_CATEGORIES = {

    "images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".svg", ".webp"],

    "documents": [".pdf", ".doc", ".docx", ".txt", ".xls", ".xlsx", ".ppt", ".pptx"],

    "videos": [".mp4", ".mkv", ".avi", ".mov", ".wmv"],

    "audio": [".mp3", ".wav", ".aac", ".flac", ".ogg"],

    "archives": [".zip", ".rar", ".tar", ".gz", ".7z"]    

}


# create directories base on categories
def create_category_directories():

    for category,_ in FILE_CATEGORIES.items():
        (target_dir / category).mkdir(parents=True, exist_ok=True)


# searching and categorizing fils
def search_and_categorize_files():

    for file in base_dir.rglob("*"):
        for category,extension in FILE_CATEGORIES.items():
            if file.suffix in extension:
                try:
                    file.copy_into(target_dir / category)

                except shutil.SameFileError:
                    pass

# run aoolication



create_category_directories()

search_and_categorize_files()