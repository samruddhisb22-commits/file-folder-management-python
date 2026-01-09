from pathlib import Path
import shutil


def create_folder():
    try:
        folder_name = input("\nEnter name for your folder: ").strip()
        p = Path(folder_name)
        p.mkdir()
        print(f"{folder_name} folder created successfully")
    except FileExistsError:
        print("Folder already exists")
    except PermissionError:
        print("Permission denied")
    except Exception as err:
        print(f"Unexpected error: {err}")


def read_file_folder():
    p = Path(".")
    items = list(p.iterdir())

    if not items:
        print("Directory is empty")
        return

    for i, v in enumerate(items, start=1):
        if v.is_dir():
            print(f"{i}. [DIR]  {v}")
        else:
            print(f"{i}. [FILE] {v}")


def update_folder():
    try:
        read_file_folder()
        old_name = input("\nEnter folder name you want to rename: ").strip()
        p = Path(old_name)

        if p.exists() and p.is_dir():
            new_name = input("Enter new folder name: ").strip()
            new_p = Path(new_name)

            if new_p.exists():
                print("A folder with this name already exists")
            else:
                p.rename(new_p)
                print(f"Folder renamed from {old_name} to {new_name}")
        else:
            print("No such folder exists")
    except Exception as err:
        print(f"Unexpected error: {err}")


def delete_folder():
    try:
        read_file_folder()
        folder_to_delete = input("\nEnter folder name you want to delete: ").strip()
        p = Path(folder_to_delete)

        if p.exists() and p.is_dir():
            shutil.rmtree(p)
            print(f"Folder '{folder_to_delete}' deleted successfully")
        else:
            print("No such folder exists")
    except PermissionError:
        print("Permission denied")
    except Exception as err:
        print(f"Unexpected error: {err}")


def create_file():
    try:
        file_name = input("\nEnter file name with extension: ").strip()
        p = Path(file_name)

        if p.exists():
            print("File already exists")
        else:
            with open(p, "w") as fs:
                data = input("Enter data for your file: ")
                fs.write(data)
            print(f"{file_name} created successfully")
    except Exception as err:
        print(f"Unexpected error: {err}")


def read_file():
    try:
        read_file_folder()
        name = input("\nEnter file name to read: ").strip()
        p = Path(name)

        if p.exists() and p.is_file():
            with open(p, "r") as fs:
                print("\nFile Content:\n")
                print(fs.read())
        else:
            print("No such file exists")
    except Exception as err:
        print(f"Unexpected error: {err}")


def update_file():
    try:
        read_file_folder()
        name = input("\nEnter file name to update: ").strip()
        p = Path(name)

        if not (p.exists() and p.is_file()):
            print("No such file exists")
            return

        print("\nOptions:")
        print("1. Rename file")
        print("2. Append data")
        print("3. Overwrite file")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a valid number")
            return

        if choice == 1:
            new_name = input("Enter new file name with extension: ").strip()
            new_p = Path(new_name)

            if new_p.exists():
                print("File with this name already exists")
            else:
                p.rename(new_p)
                print("File renamed successfully")

        elif choice == 2:
            with open(p, "a") as fs:
                data = input("Enter data to append: ")
                fs.write("\n" + data)
            print("Data appended successfully")

        elif choice == 3:
            with open(p, "w") as fs:
                data = input("Enter new content: ")
                fs.write(data)
            print("File overwritten successfully")

        else:
            print("Invalid option selected")

    except Exception as err:
        print(f"Unexpected error: {err}")


def delete_file():
    try:
        read_file_folder()
        file_name = input("\nEnter file name to delete: ").strip()
        p = Path(file_name)

        if p.exists() and p.is_file():
            p.unlink()
            print("File deleted successfully")
        else:
            print("No such file exists")
    except Exception as err:
        print(f"Unexpected error: {err}")


if __name__ == "__main__":

    while True:
        print("\nOptions:")
        print("1. Create a folder")
        print("2. Read files and folders")
        print("3. Update a folder")
        print("4. Delete a folder")
        print("5. Create a file")
        print("6. Read a file")
        print("7. Update a file")
        print("8. Delete a file")
        print("0. Exit")

        try:
            ch = int(input("\nEnter your choice: "))
        except ValueError:
            print("Please enter a valid number")
            continue

        if ch == 1:
            create_folder()
        elif ch == 2:
            read_file_folder()
        elif ch == 3:
            update_folder()
        elif ch == 4:
            delete_folder()
        elif ch == 5:
            create_file()
        elif ch == 6:
            read_file()
        elif ch == 7:
            update_file()
        elif ch == 8:
            delete_file()
        elif ch == 0:
            print("Exiting program...")
            break
        else:
            print("Invalid option")
