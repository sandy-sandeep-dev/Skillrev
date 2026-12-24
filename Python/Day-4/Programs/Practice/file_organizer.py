import os
import shutil

folder_path = input("Enter the folder path to organize: ")

if not os.path.exists(folder_path):
    print("Folder does not exist.")

else:
    for filename in os.listdir(folder_path):

        file_path = os.path.join(folder_path, filename)

        if os.path.isfile(file_path):

            extension = os.path.splitext(filename)[1][1:].lower()

            if extension:
                destination_folder = os.path.join(folder_path, extension)

                os.makedirs(destination_folder, exist_ok=True)

                shutil.move(
                    file_path,
                    os.path.join(destination_folder, filename)
                )

    print("Files organized successfully!")