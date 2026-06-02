#GUi for antivirus software
import tkinter as tk
from tkinter import filedialog
import os
import hashlib






root = tk.Tk()
root.title("Antivirus Software")
root.geometry("800x500")
#----------------------------------------simple-------------------------------------------------------
# def start_scan():
#     status_label.config(text="Status: Scanning...")
#     result_box.insert(tk.END, "Scanning in progress...\n")
#     result_box.insert(tk.END, "Checking files...\n")
#     result_box.insert(tk.END, "No threats found.\n")
#-----------------------------------------sample 2-----------------------------------------------------
# def start_scan():
#     folder = filedialog.askdirectory()
#     if not folder:
#         return 
#     status_label.config(text="Status: Scanning...")
#     result_box.delete(1.0, tk.END)
    
#     for file in os.listdir(folder):
#         result_box.insert(tk.END, f"Scanning {file}...\n")
#     status_label.config(text="Status : Scanning Complete")
#--------------------------------------------sample 3------------------------------------------------
def start_scan():

    folder = filedialog.askdirectory()

    if not folder:
        return

    status_label.config(text="Status: Scanning...")

    result_box.delete("1.0", tk.END) #Delete everything from the first character to the very endof the text box, so that we can display new results without old ones getting mixed in.

    suspicious_extensions = [
        ".exe",
        ".bat",
        ".vbs",
        ".scr",
        ".cmd",
        ".ps1"
    ]

    for file in os.listdir(folder):

        result_box.insert(tk.END, f"{file}\n")

        for ext in suspicious_extensions:

            if file.lower().endswith(ext):

                result_box.insert(
                    tk.END,
                    f"  --> SUSPICIOUS FILE DETECTED ({ext})\n"
                )

    status_label.config(text="Status: Scan Complete")

#________________________________________________________________________________________
def get_file_hash(file_path):
    sha256_hash = hashlib.sha256()   # sha256 is an algorithm that generates a unique hash value for a given file. It is commonly used in antivirus software to identify and compare files based on their content.
    with open(file_path, "rb") as file:
        while True:
            chunk = file.read(4096)
            if not chunk:
                break
            sha256_hash.update(chunk)
    return sha256_hash.hexdigest()
            
    

title_label = tk.Label(root, text="Antivirus Software", font=("Arial", 24, "bold"))
title_label.pack(pady=30)
scan_button = tk.Button(root, text="Start Scan", font=("Arial", 16), width=20, height=2,command=start_scan)
scan_button.pack(pady=10)
status_label = tk.Label(root, text="Status: Ready", font=("Arial", 14))
status_label.pack(pady=10)
result_box = tk.Text(root, width=80, height=15)  #result box to display scan results
result_box.pack(pady=10)


root.mainloop() #Without it, the window opens and closes immediately.