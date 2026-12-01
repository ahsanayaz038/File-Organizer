"""
File Organizer – Project 1

Task: Organizes files in a folder into separate folders based on their file types.

Example: In the Downloads folder:
- .jpg → Images
- .pdf → Documents
- .mp4 → Videos

"""

import shutil
from pathlib import Path

# Kis extension ki file kis folder me jayegi
FOLDERS = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mov"],
    "Music": [".mp3", ".wav"],
    "Archives": [".zip", ".rar"],
}


def get_folder_name(file_path):
    """File ki extension dekh kar folder ka naam batata hai."""
    ext = file_path.suffix.lower()
    for folder_name, extensions in FOLDERS.items():
        if ext in extensions:
            return folder_name
    return "Others"


def organize(folder_path):
    """Folder ko organize karta hai aur batata hai kitni files move hui."""
    folder = Path(folder_path)

    if not folder.exists():
        print("Ye folder nahi mila:", folder)
        return

    moved = 0
    for item in folder.iterdir():
        # Sirf files ko move karo, folders ko choro
        if not item.is_file():
            continue

        target_folder = folder / get_folder_name(item)
        target_folder.mkdir(exist_ok=True)

        target_file = target_folder / item.name

        # Agar usi naam ki file pehle se hai to naam badal do
        if target_file.exists():
            target_file = target_folder / ("copy_" + item.name)

        shutil.move(str(item), str(target_file))
        print(f"{item.name} -> {target_folder.name}/")
        moved += 1

    print(f"\nHo gaya! {moved} files organize ho gayi.")


if __name__ == "__main__":
    print("=== File Organizer ===")
    user_input = input(
        "Folder ka path likho (khali choro to Downloads use hoga): "
    ).strip()

    if user_input == "":
        # Windows par Downloads ka rasta
        folder_to_organize = str(Path.home() / "Downloads")
    else:
        folder_to_organize = user_input

    organize(folder_to_organize)
