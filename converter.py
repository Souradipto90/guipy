import os
from PIL import Image
import tkinter as tk
from tkinter import filedialog

def convert_image_format(input_file_path, output_path, target_format):
    try:
        img = Image.open(input_file_path)
        # Ensure compatibility for JPEG (cannot handle transparency/alpha)
        if target_format == "JPEG" and img.mode in ("RGBA", "P"):
            img = img.convert("RGB")
        
        img.save(output_path, target_format)
        return True
    except Exception as e:
        return str(e)

def browse_file():
    file_path = filedialog.askopenfilename(filetypes=[("Image Files", ".jpg .jpeg .png")])
    if file_path:
        entry.delete(0, tk.END)
        entry.insert(0, file_path)

def convert_image():
    input_path = entry.get()
    target_format = format_var.get()
    
    if not input_path or not os.path.exists(input_path):
        status_label.config(text="Error: Please select a valid input image.")
        return

    # --- MODIFICATION: Changed extension from .jpg to .jpeg ---
    extension = ".png" if target_format == "PNG" else ".jpeg"
    suggested_name = os.path.splitext(os.path.basename(input_path))[0] + extension
    
    output_path = filedialog.asksaveasfilename(
        defaultextension=extension,
        initialfile=suggested_name,
        filetypes=[(f"{target_format} file", f"*{extension}")]
    )

    if not output_path:  # User cancelled the save dialog
        return

    result = convert_image_format(input_path, output_path, target_format)
    
    if result is True:
        status_label.config(text=f"Success! Saved to: {os.path.basename(output_path)}")
    else:
        status_label.config(text=f"Error: {result}")

# GUI Setup
root = tk.Tk()
root.title("Image Converter")

tk.Label(root, text="Select Image File:").grid(row=0, column=0, padx=5, pady=5)
entry = tk.Entry(root, width=50)
entry.grid(row=0, column=1, padx=5, pady=5)
tk.Button(root, text="Browse", command=browse_file).grid(row=0, column=2, padx=5, pady=5)

tk.Label(root, text="Output Format:").grid(row=1, column=0, padx=5, pady=5)
format_var = tk.StringVar(root)
format_var.set('PNG')
option = tk.OptionMenu(root, format_var, 'JPEG', 'PNG')
option.grid(row=1, column=1, padx=5, pady=5)

tk.Button(root, text="Convert & Save", command=convert_image).grid(row=2, column=1, padx=5, pady=5)

status_label = tk.Label(root, text="")
status_label.grid(row=3, column=0, columnspan=3, padx=5, pady=5)

root.mainloop()
