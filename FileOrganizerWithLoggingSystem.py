import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox
import logging

# ---------------- LOGGING SETUP ----------------
logging.basicConfig(
    filename="file_organizer.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ---------------- FILE CATEGORIES ----------------
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "PDFs": [".pdf"],
    "Documents": [".doc", ".docx", ".txt", ".pptx", ".xlsx"],
    "Videos": [".mp4", ".avi", ".mkv"]
}

def organize_files():
    folder_path = filedialog.askdirectory()

    if not folder_path:
        messagebox.showwarning("Warning", "No folder selected!")
        logging.warning("No folder selected by user")
        return

    logging.info(f"Selected folder: {folder_path}")

    try:
        # Create folders
        for folder in FILE_TYPES.keys():
            os.makedirs(os.path.join(folder_path, folder), exist_ok=True)

        others_path = os.path.join(folder_path, "Others")
        os.makedirs(others_path, exist_ok=True)

        # Organize files
        for file in os.listdir(folder_path):
            file_path = os.path.join(folder_path, file)

            if os.path.isfile(file_path):
                moved = False
                for folder, extensions in FILE_TYPES.items():
                    if file.lower().endswith(tuple(extensions)):
                        shutil.move(file_path, os.path.join(folder_path, folder, file))
                        logging.info(f"Moved {file} to {folder}")
                        moved = True
                        break

                if not moved:
                    shutil.move(file_path, os.path.join(others_path, file))
                    logging.info(f"Moved {file} to Others")

        messagebox.showinfo("Success", "Files organized successfully!")
        logging.info("File organization completed successfully")

    except Exception as e:
        messagebox.showerror("Error", str(e))
        logging.error(f"Error occurred: {e}")

# ---------------- GUI WINDOW ----------------
root = tk.Tk()
root.title("Automated File Organizer")
root.geometry("420x260")
root.resizable(False, False)

label = tk.Label(root, text="Automated File Organizer", font=("Arial", 16, "bold"))
label.pack(pady=20)

button = tk.Button(
    root,
    text="Select Folder & Organize",
    font=("Arial", 12),
    bg="#2ecc71",
    fg="white",
    padx=20,
    pady=10,
    command=organize_files
)
button.pack(pady=30)

footer = tk.Label(root, text="GUI + Logging | Python Automation Project", font=("Arial", 10))
footer.pack(side="bottom", pady=10)

root.mainloop()
