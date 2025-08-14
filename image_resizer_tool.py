import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image

def resize_and_save():
    file_path = filedialog.askopenfilename()
    if not file_path:
        return

    try:
        width = int(width_entry.get())
        height = int(height_entry.get())
    except ValueError:
        messagebox.showerror("Invalid input", "Width and height must be integers.")
        return

    with Image.open(file_path) as img:
        resized_img = img.resize((width, height))
        save_path = filedialog.asksaveasfilename(defaultextension=".jpg",
                                                 filetypes=[("JPEG files", "*.jpg"), ("PNG files", "*.png")])
        if save_path:
            resized_img.save(save_path)
            messagebox.showinfo("Success", f"Image saved to {save_path}")

# GUI setup
root = tk.Tk()
root.title("Image Resizer Tool")
root.configure(bg="black")


tk.Label(root, text="Width:").grid(row=0, column=0, padx=10, pady=10)
width_entry = tk.Entry(root)
width_entry.grid(row=0, column=1, padx=10, pady=10)

tk.Label(root, text="Height:").grid(row=1, column=0, padx=10, pady=10)
height_entry = tk.Entry(root)
height_entry.grid(row=1, column=1, padx=10, pady=10)

tk.Button(root, text="Select Image & Resize",bg= "grey",fg="black",command=resize_and_save).grid(row=2, column=0, columnspan=2, pady=20)

root.mainloop()
