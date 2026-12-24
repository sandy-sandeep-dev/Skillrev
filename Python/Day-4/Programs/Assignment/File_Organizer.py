import os
import shutil

def organize_files(folder_path):

    if not os.path.exists(folder_path):
        print("Error: Folder does not exist.")
        return

    files_moved = 0

    for filename in os.listdir(folder_path):

        file_path = os.path.join(folder_path, filename)

        if os.path.isfile(file_path):

            extension = os.path.splitext(filename)[1].lower()

            if extension:
                folder_name = extension[1:].upper()
                destination = os.path.join(folder_path, folder_name)

                os.makedirs(destination, exist_ok=True)

                shutil.move(
                    file_path,
                    os.path.join(destination, filename)
                )

                files_moved += 1

    print(f"Organization completed! {files_moved} files moved.")


folder = input("Enter folder path to organize: ")

organize_files(folder)