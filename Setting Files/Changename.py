import os

# path to your YOLO labels folder
labels_path = r"C:\Users\vidye\OneDrive\Desktop\PythonFile\AI\project-5-at-2025-08-26-11-01-9c02eb68\labels"   # change if needed

for filename in os.listdir(labels_path):
    if filename.endswith(".txt"):
        old_path = os.path.join(labels_path, filename)
        
        # take the part after "-" and before ".txt"
        if "-" in filename:
            new_name = filename.split("-")[-1]  # e.g. "10.txt"
            new_path = os.path.join(labels_path, new_name)
            
            # rename
            os.rename(old_path, new_path)
            print(f"Renamed: {filename} → {new_name}")
