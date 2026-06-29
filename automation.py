import os
import shutil
import logging
from datetime import datetime

log_file = "automation.log"

logging.basicConfig(
    filename=log_file,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filemode="a"
)

def rename_files(folder_path):

    try:

        files = os.listdir(folder_path)

        file_count = 0

        for file in files:

            old_path = os.path.join(folder_path, file)

            if os.path.isfile(old_path):

                file_count += 1

                extension = os.path.splitext(file)[1]

                new_name = f"file_{file_count}{extension}"

                new_path = os.path.join(folder_path, new_name)

                os.rename(old_path, new_path)

                print(f"Renamed: {file} -> {new_name}")

                logging.info(f"Renamed {file} to {new_name}")

        if file_count == 0:
            print("No files found.")

    except Exception as e:

        print("Error:", e)

        logging.error(str(e))


def sort_files(folder_path):

    try:

        files = os.listdir(folder_path)

        file_count = 0

        for file in files:

            source = os.path.join(folder_path, file)

            if os.path.isfile(source):

                file_count += 1

                extension = os.path.splitext(file)[1][1:]

                if extension == "":
                    extension = "others"

                destination_folder = os.path.join(
                    folder_path,
                    extension
                )

                os.makedirs(destination_folder, exist_ok=True)

                destination = os.path.join(
                    destination_folder,
                    file
                )

                shutil.move(source, destination)

                print(f"Moved {file} -> {extension}")

                logging.info(
                    f"Moved {file} to {extension}"
                )

        if file_count == 0:
            print("No files found.")

    except Exception as e:

        print("Error:", e)

        logging.error(str(e))


def clean_empty_folders(folder_path):

    try:

        deleted_count = 0

        for folder in os.listdir(folder_path):

            full_path = os.path.join(
                folder_path,
                folder
            )

            if os.path.isdir(full_path):

                if len(os.listdir(full_path)) == 0:

                    os.rmdir(full_path)

                    deleted_count += 1

                    print(
                        f"Deleted empty folder: {folder}"
                    )

                    logging.info(
                        f"Deleted empty folder {folder}"
                    )

        if deleted_count == 0:

            print("No empty folders found.")

    except Exception as e:

        print("Error:", e)

        logging.error(str(e))


def main():

    print("\n===== FILE AUTOMATION SYSTEM =====")

    folder = input(
        "Enter folder path: "
    ).strip()

    if not os.path.exists(folder):

        print("Folder does not exist.")

        return

    files = os.listdir(folder)

    if len(files) == 0:

        print("Folder is empty.")

        return

    print("\n1. Rename files")
    print("2. Sort files")
    print("3. Clean empty folders")

    choice = input(
        "Choose option (1-3): "
    )

    if choice == "1":

        rename_files(folder)

    elif choice == "2":

        sort_files(folder)

    elif choice == "3":

        clean_empty_folders(folder)

    else:

        print("Invalid choice")

        return

    print("\nTask completed successfully.")

    logging.info("Task completed")

if __name__ == "__main__":

    main()