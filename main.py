import os
import shutil

# Folder names
folders = ["TXT Files", "SVG FILES", "PNG FILES"]

# Create folders if they don't exist
for folder in folders:
    if not os.path.exists(folder):
        os.mkdir(folder)
print("✅ All Directories are ready.")

# Source and destination paths
source_folder = "C:\\Users\\Admin\\OneDrive\\Documents\\Machine Learning\\Python\\Clear the Clutter"
destination_folder = [
    os.path.join(source_folder, "TXT Files"),
    os.path.join(source_folder, "PNG FILES"),
    os.path.join(source_folder, "SVG FILES")
]

# Move files to their respective folders
for file_name in os.listdir(source_folder):
    if file_name.endswith(".txt"):
        shutil.move(os.path.join(source_folder, file_name), destination_folder[0])
        print(f"Moved: {file_name} → TXT Files")
    elif file_name.endswith(".png"):
        shutil.move(os.path.join(source_folder, file_name), destination_folder[1])
        print(f"Moved: {file_name} → PNG FILES")
    elif file_name.endswith(".svg"):
        shutil.move(os.path.join(source_folder, file_name), destination_folder[2])
        print(f"Moved: {file_name} → SVG FILES")

# Rename files in each destination folder
base_name = "File"
for folder in destination_folder:
    files = os.listdir(folder)

    for index, filename in enumerate(files, start=1):
        extension = os.path.splitext(filename)[1]
        new_name = f"{base_name}{index}{extension}"
        old_path = os.path.join(folder, filename)
        new_path = os.path.join(folder, new_name)
        os.rename(old_path, new_path)
        print(f"{folder} → {filename} renamed to {new_name}")

print("✅ All files moved and renamed successfully!")
