import os
import hashlib
import tkinter as tk
from tkinter import filedailog, scrolledtext

virus_db = {
    "5d41402abc4b2a76b9719d911017c592" : "Demo virus A",
    "7d793037a0760186574b0282f2f435e7": "Demo virus B"
}

def calculate_hash(filepath):
    hasher = hashlib.md5()
    try:
        with open(filepath, "rb") as file:
            while chunk := file.read(4096):
                hasher.update(chunk)
        return hasher.hexdigest()
    except:
        return None

def scan_folder(folder):
    output_box.delete(1.0,tk.END)
    output_box.insert(tk.END, f"Scanning: {folder}\n\n")
    for root, dirs, files in os.walk(folder):
        for name in files:
            path = os.path.join(root , name)
            file_hash = calculate_hash(path)

            if file_hash in virus_db:
                output_box.insert (
                    tk.END,
                    f"[ALERT] Virus detected: {path}\n",
                    f"Name: {virus_db[file_hash]}\n\n"
                )
            else:
                output_box.insert(tk.END, f"[SAFE] {path}\n")
def choose_folder():
    folder = filedailog.askdirectory()
    if folder:
        folder_path.set(folder)

def start_scan():
    folder = folder_path.get()
    if folder:
        scan_folder(folder)

app = tk.Tk()
app.title("Mini virus scanner")
app.geometry("700x450")

folder_path = tk.StringVar()

tk.Label(app,text="select folder:").pack(pady=5)
tk.Entry(app,textvariable=folder_path, width=70).pack(pady=5)
tk.Button(app,text="Browse", command=choose_folder).pack(pady=5)

tk.Button(app,text="start scan", command=start_scan).pack(pady=10)

output_box=scrolledtext.ScrolledText(app,width=85,height=18)
output_box.pack(pady=10)

app.mainloop()