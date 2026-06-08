import os      # Key Concept: os [cite: 20]
import shutil  # Key Concept: shutil [cite: 20]

def organize_photos():
    # 1. Get the folder where this script is saved
    source_folder = os.path.dirname(os.path.abspath(__file__))
    destination_folder = os.path.join(source_folder, "Moved_Images")
    
    print(f"Scanning folder: {source_folder} for real .jpg files...\n")
    
    # 2. Create the destination folder if it doesn't exist yet [cite: 18]
    if not os.path.exists(destination_folder):
        os.makedirs(destination_folder)
        print("Created new folder: 'Moved_Images'")

    # 3. Loop through all files in this specific folder
    file_count = 0
    for filename in os.listdir(source_folder):
        # Check for real .jpg files [cite: 18]
        if filename.lower().endswith(".jpg"):
            source_path = os.path.join(source_folder, filename)
            destination_path = os.path.join(destination_folder, filename)
            
            # Key Concept: Move the file [cite: 18, 20]
            shutil.move(source_path, destination_path)
            print(f"Moved: {filename} -> Moved_Images/")
            file_count += 1
            
    if file_count == 0:
        print("No real .jpg files found. Add some .jpg pictures into this exact folder and run it again!")
    else:
        print(f"\nSuccess! Successfully moved {file_count} real image(s).")

if __name__ == "__main__":
    organize_photos()