"""
Steganography Application - Hide and reveal secret messages in images
Author: Your Name
License: MIT
"""

import sys
import os
import json
import hashlib
from tkinter import Tk, Frame, Label, Button, Text, Scrollbar, PhotoImage
from tkinter import filedialog, simpledialog, messagebox
from tkinter import GROOVE, WORD, END
from PIL import Image, ImageTk
from stegano import lsb


class SteganographyApp:
    """Main application class for the steganography tool."""
    
    def __init__(self):
        self.root = None
        self.filename = None
        self.secret = None
        self.hidden_dir = self._get_hidden_directory()
        self.owner_password_file = os.path.join(self.hidden_dir, "owner_password.json")
        self.security_password_file = os.path.join(self.hidden_dir, "security_password.json")
        self.predefined_owner_password = "owner123"  # Change this for production
        
    @staticmethod
    def _get_hidden_directory():
        """Get the path for the hidden directory."""
        if sys.platform == 'win32':
            hidden_dir = os.path.join(os.getenv('APPDATA'), '.steganography_app')
        else:
            hidden_dir = os.path.join(os.getenv('HOME'), '.steganography_app')

        if not os.path.exists(hidden_dir):
            os.makedirs(hidden_dir)

        return hidden_dir

    @staticmethod
    def resource_path(relative_path):
        """Get the absolute path to the resource, works for dev and for PyInstaller."""
        try:
            # PyInstaller creates a temp folder and stores path in _MEIPASS
            base_path = sys._MEIPASS
        except Exception:
            base_path = os.path.abspath(".")

        return os.path.join(base_path, relative_path)

    @staticmethod
    def hash_password(password):
        """Hash a password using SHA-256."""
        return hashlib.sha256(password.encode()).hexdigest()

    def setup_application(self):
        """Setup the application by setting up the security password."""
        if not os.path.exists(self.owner_password_file):
            # Prompt for the owner password
            owner_password = simpledialog.askstring(
                "Setup", "Enter the owner password:", show='*'
            )
            
            if owner_password == self.predefined_owner_password:
                with open(self.owner_password_file, "w") as f:
                    json.dump({"owner_password_hash": self.hash_password(owner_password)}, f)

                # Prompt for the security password and save it
                security_password = simpledialog.askstring(
                    "Setup", "Enter a security password for daily access:", show='*'
                )
                
                if security_password:
                    with open(self.security_password_file, "w") as f:
                        json.dump({"security_password_hash": self.hash_password(security_password)}, f)
                    return True
            else:
                messagebox.showerror("Error", "Incorrect owner password!")
                return False
        return True

    def check_password(self):
        """Prompt the user for the security password and verify it."""
        if not os.path.exists(self.owner_password_file):
            if self.setup_application():
                return True
            else:
                messagebox.showerror("Error", "Setup failed. Please restart the application.")
                return False

        with open(self.security_password_file, "r") as f:
            stored_password_data = json.load(f)

        security_password = simpledialog.askstring(
            "Security Password", "Enter the security password:", show='*'
        )
        
        if security_password and self.hash_password(security_password) == stored_password_data["security_password_hash"]:
            return True
        else:
            messagebox.showerror("Error", "Incorrect security password!")
            return False

    def show_image(self):
        """Open and display an image file."""
        self.filename = filedialog.askopenfilename(
            initialdir=os.getcwd(),
            title='Select Image File',
            filetypes=(
                ("PNG file", "*.png"),
                ("JPG File", "*.jpg"),
                ("JPEG File", "*.jpeg"),
                ("All files", "*.*")
            )
        )
        
        if self.filename:
            try:
                img = Image.open(self.filename)
                img.thumbnail((250, 250))  # Resize to fit
                img = ImageTk.PhotoImage(img)
                self.lbl.configure(image=img, width=250, height=250)
                self.lbl.image = img
            except Exception as e:
                messagebox.showerror("Error", f"Failed to open image: {str(e)}")

    def hide_data(self):
        """Hide message in the selected image."""
        if not self.filename:
            messagebox.showwarning("Warning", "Please select an image first!")
            return
            
        message = self.text1.get(1.0, END).strip()
        
        if not message:
            messagebox.showwarning("Warning", "Please enter a message to hide!")
            return
            
        try:
            self.secret = lsb.hide(str(self.filename), message)
            messagebox.showinfo("Success", "Message hidden successfully! Click 'Save Image' to save.")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to hide message: {str(e)}")

    def show_data(self):
        """Reveal hidden message from the selected image."""
        if not self.filename:
            messagebox.showwarning("Warning", "Please select an image first!")
            return
            
        try:
            clear_message = lsb.reveal(self.filename)
            self.text1.delete(1.0, END)
            if clear_message:
                self.text1.insert(END, clear_message)
            else:
                messagebox.showinfo("Info", "No hidden message found in this image.")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to reveal message: {str(e)}")

    def save_image(self):
        """Save the image with hidden message."""
        if not self.secret:
            messagebox.showwarning("Warning", "Please hide a message first!")
            return
            
        save_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG files", "*.png"), ("All files", "*.*")]
        )
        
        if save_path:
            try:
                self.secret.save(save_path)
                messagebox.showinfo("Success", f"Image saved successfully to:\n{save_path}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save image: {str(e)}")

    def create_gui(self):
        """Create the main GUI interface."""
        self.root.deiconify()
        self.root.title("Steganography - Let The Secret Remain The Secret")
        self.root.geometry("700x500+250+180")
        self.root.resizable(False, False)
        self.root.configure(bg="#2f4155")

        # Try to load icon and logo if they exist
        try:
            image_icon = PhotoImage(file=self.resource_path("logo.jpg"))
            self.root.iconphoto(False, image_icon)
        except:
            pass  # Icon file not found, continue without it

        try:
            logo = PhotoImage(file=self.resource_path("logo.png"))
            Label(self.root, image=logo, bg="#2f4155").place(x=100, y=0)
            # Keep a reference to prevent garbage collection
            self.root.logo = logo
        except:
            pass  # Logo file not found, continue without it

        # Title labels
        Label(
            self.root,
            text="Your Message Your Privacy",
            bg="#2d4155",
            fg="#fcbfbc",
            font="arial 20 bold"
        ).place(x=170, y=20)
        
        Label(
            self.root,
            text="STEGANOGRAPHY",
            bg="#2d4155",
            fg="#fcbfbc",
            font="papyrus 14 bold"
        ).place(x=260, y=51)

        # First Frame - Image display
        f = Frame(self.root, bd=3, bg="black", width=340, height=280, relief=GROOVE)
        f.place(x=10, y=80)

        self.lbl = Label(f, bg="black")
        self.lbl.place(x=40, y=10)

        # Second Frame - Text area
        frame2 = Frame(self.root, bd=5, width=340, height=280, bg="black", relief=GROOVE)
        frame2.place(x=350, y=80)

        self.text1 = Text(
            frame2,
            font="Roboto 12",
            bg="#fcbfbc",
            fg="black",
            relief=GROOVE,
            wrap=WORD
        )
        self.text1.place(x=0, y=0, width=320, height=295)

        scrollbar1 = Scrollbar(frame2)
        scrollbar1.place(x=320, y=0, height=300)
        scrollbar1.configure(command=self.text1.yview)
        self.text1.configure(yscrollcommand=scrollbar1.set)

        # Third Frame - Image controls
        frame3 = Frame(self.root, bd=3, bg="#2f4155", width=330, height=100, relief=GROOVE)
        frame3.place(x=10, y=370)

        Button(
            frame3,
            text="Open Image",
            width=10,
            bg="#fcbfbc",
            height=2,
            font="arial 14 bold",
            command=self.show_image
        ).place(x=20, y=30)
        
        Button(
            frame3,
            text="Save Image",
            width=10,
            bg="#fcbfbc",
            height=2,
            font="arial 14 bold",
            command=self.save_image
        ).place(x=180, y=30)
        
        Label(
            frame3,
            text="Picture, Image, Photo File",
            bg="#2f4155",
            fg="#fcbfbc"
        ).place(x=80, y=5)

        # Fourth Frame - Data controls
        frame4 = Frame(self.root, bd=3, bg="#2f4155", width=330, height=100, relief=GROOVE)
        frame4.place(x=360, y=370)

        Button(
            frame4,
            text="Hide Data",
            width=10,
            bg="#fcbfbc",
            height=2,
            font="arial 14 bold",
            command=self.hide_data
        ).place(x=20, y=30)
        
        Button(
            frame4,
            text="Show Data",
            width=10,
            bg="#fcbfbc",
            height=2,
            font="arial 14 bold",
            command=self.show_data
        ).place(x=180, y=30)
        
        Label(
            frame4,
            text="Hide or View The Shared Content",
            bg="#2f4155",
            fg="#fcbfbc"
        ).place(x=80, y=5)

    def run(self):
        """Run the application."""
        self.root = Tk()
        self.root.withdraw()  # Hide the root window initially

        # Check the password before showing the main window
        if self.check_password():
            self.create_gui()
            self.root.mainloop()
        else:
            self.root.destroy()


def main():
    """Main entry point for the application."""
    app = SteganographyApp()
    app.run()


if __name__ == "__main__":
    main()
