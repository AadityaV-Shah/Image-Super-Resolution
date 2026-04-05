import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from sr_model.super_resolution import SuperResolutionModel  # Corrected import

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Super-Resolution")
        self.root.geometry("1024x768")
        self.root.configure(bg="#2c2f33")

        # Initialize SR model
        self.sr_model = SuperResolutionModel("C:/Users/Predator/Desktop/UG Project/main_application/sr_model/vdsr_model.pth")  # Correct path to the model file

        # Selected image path
        self.image_path = None

        # UI Components
        self.create_ui()

    def create_ui(self):
        # Title
        title_label = tk.Label(self.root, text="Super-Resolution Application", 
                               font=("Arial", 24, "bold"), bg="#2c2f33", fg="#ffffff")
        title_label.pack(pady=20)

        # Buttons
        button_frame = tk.Frame(self.root, bg="#2c2f33")
        button_frame.pack(pady=50)

        select_button = tk.Button(button_frame, text="Select Image", font=("Arial", 14), bg="#7289da", fg="#ffffff",
                                  padx=20, pady=10, command=self.select_image)
        select_button.grid(row=0, column=0, padx=20)

        start_button = tk.Button(button_frame, text="Start", font=("Arial", 14), bg="#43b581", fg="#ffffff",
                                 padx=20, pady=10, command=self.start_super_resolution)
        start_button.grid(row=0, column=1, padx=20)

        # Image Display Area
        self.image_frame = tk.Frame(self.root, bg="#2c2f33")
        self.image_frame.pack(pady=20, fill="both", expand=True)

        self.original_image_label = tk.Label(self.image_frame, text="Original Image", font=("Arial", 12), bg="#2c2f33", fg="#ffffff")
        self.original_image_label.grid(row=0, column=0, padx=20)

        self.processed_image_label = tk.Label(self.image_frame, text="Processed Image", font=("Arial", 12), bg="#2c2f33", fg="#ffffff")
        self.processed_image_label.grid(row=0, column=1, padx=20)

    def select_image(self):
        file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.jpg;*.jpeg;*.png")])
        if file_path:
            self.image_path = file_path
            self.display_image(file_path, self.original_image_label)

    def start_super_resolution(self):
        if not self.image_path:
            messagebox.showerror("Error", "Please select an image first.")
            return

        try:
            # Perform super-resolution
            sr_image = self.sr_model.enhance_image(self.image_path)

            # Save to desktop
            desktop = os.path.join(os.path.expanduser("~"), "Desktop")
            save_path = os.path.join(desktop, "super_resolved_image.jpg")
            self.sr_model.save_image(sr_image, save_path)

            # Display processed image
            self.display_image(save_path, self.processed_image_label)

            messagebox.showinfo("Success", f"Image saved to Desktop as 'super_resolved_image.jpg'")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")

    def display_image(self, image_path, label):
        image = Image.open(image_path)
        image = image.resize((400, 400), Image.Resampling.LANCZOS)
        image_tk = ImageTk.PhotoImage(image)
        label.config(image=image_tk)
        label.image = image_tk  # Keep a reference to avoid garbage collection


if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()
