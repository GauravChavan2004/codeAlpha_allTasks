import os
import shutil

source_folder = r"C:\Users\gaura\OneDrive\Pictures\source file"
destination_folder = r"C:\Users\gaura\OneDrive\Pictures\Destination File"

if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)

for filename in os.listdir(source_folder):
    if filename.lower().endswith(".jpg"):
        src = os.path.join(source_folder, filename)
        dst = os.path.join(destination_folder, filename)
        shutil.move(src, dst)
        print(f"Moved files: {filename}")

print("All .jpg files have been moved successfully!!!")

