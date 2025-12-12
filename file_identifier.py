import binascii
import os
import tkinter as tk
from tkinter import filedialog, messagebox

# Magic numbers dictionary
MAGIC_NUMBERS = {
    "89504E47": "PNG",
    "FFD8FF": "JPEG",
    "25504446": "PDF",
    "504B0304": "ZIP",
    "47494638": "GIF",
    "494433": "MP3"
}

# Function to read the file header (magic number)
def get_file_magic_number(file_path, num_bytes=4):
    with open(file_path, 'rb') as f:
        file_header = f.read(num_bytes)
    return binascii.hexlify(file_header).upper().decode()

# Function to identify file type
def identify_file_type(file_path):
    magic_number = get_file_magic_number(file_path)
    for magic, filetype in MAGIC_NUMBERS.items():
        if magic_number.startswith(magic):
            return filetype
    return "Unknown"

# Function to handle file selection and display result
def select_file():
    file_path = filedialog.askopenfilename()
    if file_path:
        detected_type = identify_file_type(file_path)
        ext = os.path.splitext(file_path)[1].lower().replace('.', '')
        
        # Compare detected type with extension
        if detected_type.lower() != ext:
            messagebox.showwarning(
                "Mismatch Detected",
                f"Detected: {detected_type}\nFile Extension: {ext}\n\n⚠ The file extension may be fake!"
            )
        else:
            messagebox.showinfo("File Type", f"Detected File Type: {detected_type}")

# GUI Setup
root = tk.Tk()
root.title("File Type Identifier")
root.geometry("300x150")

label = tk.Label(root, text="Click the button to choose a file", font=("Arial", 12))
label.pack(pady=20)

btn = tk.Button(root, text="Select File", command=select_file, font=("Arial", 12))
btn.pack(pady=10)

root.mainloop()
