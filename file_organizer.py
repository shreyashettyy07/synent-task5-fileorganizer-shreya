import os
import shutil

def organize_files(directory):
    # Dictionary mapping folder names to their file extensions
    file_types = {
        "Images": ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg'],
        "Docs": ['.pdf', '.doc', '.docx', '.txt', '.xls', '.xlsx', '.ppt', '.pptx', '.csv'],
        "Videos": ['.mp4', '.mkv', '.avi', '.mov', '.wmv']
    }

    # Check if the provided directory exists
    if not os.path.exists(directory):
        print(f"❌ Error: The directory '{directory}' does not exist.")
        return

    print(f"📁 Organizing files in: {directory}\n")

    # Loop through all items in the directory
    for filename in os.listdir(directory):
        file_path = os.path.join(directory, filename)

        # Skip if the item is already a folder
        if os.path.isdir(file_path):
            continue

        # Extract the file extension and convert to lowercase for accurate matching
        _, extension = os.path.splitext(filename)
        extension = extension.lower()

        moved = False

        # Check which category the file belongs to
        for folder_name, extensions in file_types.items():
            if extension in extensions:
                # Create the target folder if it does not exist
                folder_path = os.path.join(directory, folder_name)
                if not os.path.exists(folder_path):
                    os.makedirs(folder_path)
                    print(f"📁 Created folder: {folder_name}")

                # Move the file to the new folder
                destination = os.path.join(folder_path, filename)
                shutil.move(file_path, destination)
                print(f"✅ Moved: {filename} -> {folder_name}/")
                moved = True
                break
        
        # Optional: Move unmatched files to an "Others" folder
        if not moved and extension != "":
            other_folder = os.path.join(directory, "Others")
            if not os.path.exists(other_folder):
                os.makedirs(other_folder)
            
            destination = os.path.join(other_folder, filename)
            shutil.move(file_path, destination)
            print(f"✅ Moved: {filename} -> Others/")

    print("\n🎉 File organization complete! Clean directory structure achieved.")

if __name__ == "__main__":
    print("--- File Organizer ---")
    target_dir = input("Enter the full path of the folder you want to organize: ")
    organize_files(target_dir)