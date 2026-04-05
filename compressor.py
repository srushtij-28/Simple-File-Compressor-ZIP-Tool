import shutil
import os

path = input("Enter file/folder path: ")

if not os.path.exists(path):
    print("Invalid path")
else:
    base_name = os.path.basename(path)
    archive_name = base_name

    shutil.make_archive(archive_name, 'zip', path)

    print(f"Archive created: {archive_name}.zip")
