import os
import json
import zipfile


#makes a new json file
def create():
    file = input("Name of the new file: ")
    folder = input("Folder to place it in: ")

    os.makedirs(folder, exist_ok=True)
    file_path = os.path.join(folder, file)

    if os.path.exists(file_path):
        print("File already exists:", file_path)
        return

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump({"name": file}, f, indent=4)

    print("Created:", file_path)

#compress any file
def compress():
    file = input("File to compress: ")
    folder = input("Folder to compress to:")
    path = os.path.join(folder, file)

    if not os.path.isfile(path):
        print("No such file:", path)
        return

    zip_path = path + ".zip"

    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(path, arcname=file)

    print("Compressed to:", zip_path)

#decompress any file
def decompress():
    zip_file = input("Zip file to extract: ")
    folder = input("Folder to extract from:")
    zip_path = os.path.join(folder, zip_file)

    if not os.path.isfile(zip_path):
        print("No such zip:", zip_path)
        return

    with zipfile.ZipFile(zip_path, "r") as z:
        z.extractall(folder)

    print("Extracted into:", folder)

def main():
    running = True

    while running:
        action = input("compress, decompress, create, or close: ").lower()

        if action == "compress":
            compress()
        elif action == "decompress":
            decompress()
        elif action == "create":
            create()
        elif action == "close":
            running = False
        else:
            print("Invalid option.")

main()
