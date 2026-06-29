import os

# Get the directory where this script is located
base_dir = os.path.dirname(os.path.abspath(__file__))

# Build correct path to images folder
folder = os.path.join(base_dir, "images")

# Check if folder exists (debug help)
if not os.path.exists(folder):
    print("Folder not found:", folder)
    exit()

files = sorted(os.listdir(folder))

image_files = [f for f in files if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
image_files.sort()

for i, filename in enumerate(image_files[:50], start=1):
    old_path = os.path.join(folder, filename)
    new_name = f"etc{i:02d}.jpg"
    new_path = os.path.join(folder, new_name)

    os.rename(old_path, new_path)
    print(f"{filename} → {new_name}")

print("Done! All images renamed")
