# Steganography Application

A secure, password-protected steganography application built with Python and Tkinter. Hide and reveal secret messages within images using LSB (Least Significant Bit) steganography.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.7%2B-blue.svg)

## Features

- 🔒 **Password Protection**: Two-tier security with owner and daily access passwords
- 🖼️ **Image Steganography**: Hide text messages within PNG, JPG, and JPEG images
- 💾 **Save & Load**: Save images with hidden messages and reveal messages from existing images
- 🎨 **User-Friendly GUI**: Clean and intuitive interface built with Tkinter
- 🔐 **Secure Storage**: Passwords are hashed using SHA-256 and stored securely

## Screenshots

![Application Interface](screenshots/main_interface.png)

## Installation

### Prerequisites

- Python 3.7 or higher
- pip package manager

### Clone the Repository

```bash
git clone https://github.com/yourusername/steganography-app.git
cd steganography-app
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Optional: Install in Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

### Running the Application

```bash
python steganography_app.py
```

### First-Time Setup

1. **Owner Password**: On first launch, you'll be prompted to enter the owner password (default: `owner123`)
   - ⚠️ **IMPORTANT**: Change this in the code before deploying!
2. **Security Password**: Set your daily access password
3. The application will remember these credentials for future use

### Hiding a Message

1. Click **"Open Image"** to select an image file
2. Type your secret message in the text area
3. Click **"Hide Data"** to embed the message
4. Click **"Save Image"** to save the image with the hidden message

### Revealing a Message

1. Click **"Open Image"** to select an image with a hidden message
2. Click **"Show Data"** to reveal the hidden message
3. The message will appear in the text area

## Configuration

### Changing the Owner Password

Edit `steganography_app.py` and modify this line:

```python
self.predefined_owner_password = "owner123"  # Change this to your desired password
```

### Resetting Passwords

Delete the hidden configuration directory:

- **Windows**: `%APPDATA%\.steganography_app`
- **macOS/Linux**: `~/.steganography_app`

The application will prompt for new passwords on next launch.

## Building Executable

You can create a standalone executable using PyInstaller:

```bash
# Install PyInstaller
pip install pyinstaller

# Build executable
pyinstaller --onefile --windowed --icon=logo.ico steganography_app.py
```

The executable will be in the `dist/` folder.

## Security Considerations

- ⚠️ **Change the default owner password** before using in production
- Passwords are stored as SHA-256 hashes
- Keep your password files secure
- LSB steganography is detectable with proper analysis tools
- This tool is for educational and personal use

## How It Works

This application uses LSB (Least Significant Bit) steganography to hide messages:

1. **Hiding**: The message is converted to binary and embedded in the least significant bits of the image pixels
2. **Revealing**: The least significant bits are extracted and converted back to text
3. **Minimal Impact**: Changes to pixel values are imperceptible to the human eye

## File Structure

```
steganography-app/
│
├── steganography_app.py    # Main application file
├── requirements.txt         # Python dependencies
├── README.md               # This file
├── LICENSE                 # MIT License
├── .gitignore             # Git ignore rules
├── logo.png               # Optional: Application logo
├── logo.jpg               # Optional: Application icon
└── screenshots/           # Optional: Screenshots folder
    └── main_interface.png
```

## Dependencies

- **Pillow**: Image processing
- **stegano**: Steganography library
- **tkinter**: GUI framework (included with Python)

## Troubleshooting

### "No module named 'tkinter'"

Install tkinter:
- **Ubuntu/Debian**: `sudo apt-get install python3-tk`
- **Fedora**: `sudo dnf install python3-tkinter`
- **macOS**: Tkinter is included with Python

### "Failed to open image"

- Ensure the image format is PNG, JPG, or JPEG
- Check file permissions
- Try with a different image

### Password Reset

Delete the configuration directory and restart the application:
```bash
# Windows
rmdir /s %APPDATA%\.steganography_app

# macOS/Linux
rm -rf ~/.steganography_app
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- [Stegano](https://github.com/cedricbonhomme/Stegano) - Python steganography library
- [Pillow](https://python-pillow.org/) - Python Imaging Library

## Disclaimer

This tool is provided for educational and legitimate purposes only. Users are responsible for complying with all applicable laws and regulations. The developers assume no liability for misuse of this software.

## Contact

Your Name - [@yourtwitter](https://twitter.com/yourtwitter)

Project Link: [https://github.com/yourusername/steganography-app](https://github.com/yourusername/steganography-app)

---

⭐ Star this repository if you find it helpful!
