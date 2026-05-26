import os
import shutil
from pathlib import Path

# File categories
FILE_TYPES = {
    "Images": [".jpg", ".png", ".jpeg"],
    "Documents": [".pdf", ".txt", ".docx"],
    "Python_Code": [".py"],
    "Videos": [".mp4"]
}

# User input
source_folder = input("Enter folder path: ")

path = Path(source_folder)

# Check path
if not path.exists():
    print("Invalid folder path!")
    exit()

# Scan files
for file in path.iterdir():

    if file.is_file():

        moved = False

        # Check categories
        for folder_name, extensions in FILE_TYPES.items():

            if file.suffix.lower() in extensions:

                target_folder = path / folder_name
                target_folder.mkdir(exist_ok=True)

                target_file = target_folder / file.name

                # Duplicate filename handling
                counter = 1

                while target_file.exists():
                    target_file = target_folder / f"{file.stem}({counter}){file.suffix}"
                    counter += 1

                shutil.move(str(file), str(target_file))

                print(f"Moved: {file.name} -> {folder_name}")

                moved = True
                break

        # Other files
        if not moved:

            other_folder = path / "Other"
            other_folder.mkdir(exist_ok=True)

            shutil.move(str(file), str(other_folder / file.name))

            print(f"Moved: {file.name} -> Other")

print("File organization completed!")