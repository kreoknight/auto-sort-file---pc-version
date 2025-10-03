import tkinter as tk
from tkinter import filedialog, messagebox
import os
import shutil

# Dictionary mapping file extensions to folder names
type_folders = {
    "Documents": ['.pdf', '.doc', '.docx', '.txt', '.xls', '.xlsx', '.ppt', '.pptx'],
    "Images": ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff'],
    "Videos": ['.mp4', '.mov', '.avi', '.mkv', '.flv'],
    "Music": ['.mp3', '.wav', '.aac', '.flac'],
    "Archives": ['.zip', '.rar', '.7z', '.tar', '.gz'],
    "Executables": ['.exe', '.msi', '.bat'],
}

def sort_files_to_separate_folder(folder_path):
    if not os.path.isdir(folder_path):
        return "Invalid folder path"

    sorted_folder = os.path.join(folder_path, "Sorted_Files")
    if not os.path.exists(sorted_folder):
        os.makedirs(sorted_folder)

    def make_folder(folder):
        if not os.path.exists(folder):
            os.makedirs(folder)

    # Only sort files, not folders
    for item in os.listdir(folder_path):
        item_path = os.path.join(folder_path, item)
        if os.path.isfile(item_path):
            _, ext = os.path.splitext(item)
            ext = ext.lower()
            moved = False
            for folder_name, extensions in type_folders.items():
                if ext in extensions:
                    dest_folder = os.path.join(sorted_folder, folder_name)
                    make_folder(dest_folder)
                    shutil.move(item_path, os.path.join(dest_folder, item))
                    moved = True
                    break
            if not moved:
                dest_folder = os.path.join(sorted_folder, "Others")
                make_folder(dest_folder)
                shutil.move(item_path, os.path.join(dest_folder, item))

    return f"Files sorted successfully into folder: {sorted_folder}"

def browse_and_sort():
    folder_selected = filedialog.askdirectory()
    if folder_selected:
        result = sort_files_to_separate_folder(folder_selected)
        messagebox.showinfo("Result", result)

root = tk.Tk()
root.title("File Sorter by Type")
root.geometry("300x150")

btn_browse = tk.Button(root, text="Select Folder and Sort", command=browse_and_sort)
btn_browse.pack(expand=True)

root.mainloop()
