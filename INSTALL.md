# Installation Guide

Complete installation guide for the Steganography Application.

## Table of Contents
- [System Requirements](#system-requirements)
- [Installation Methods](#installation-methods)
  - [Method 1: From Source (Recommended for Developers)](#method-1-from-source)
  - [Method 2: Using pip](#method-2-using-pip)
  - [Method 3: Standalone Executable](#method-3-standalone-executable)
- [Platform-Specific Instructions](#platform-specific-instructions)
- [Troubleshooting](#troubleshooting)

## System Requirements

### Minimum Requirements
- **Operating System**: Windows 7+, macOS 10.12+, or Linux (Ubuntu 18.04+)
- **Python**: 3.7 or higher
- **RAM**: 512 MB
- **Disk Space**: 50 MB free space
- **Display**: 800x600 minimum resolution

### Recommended
- **Python**: 3.9 or higher
- **RAM**: 2 GB
- **Disk Space**: 100 MB free space

## Installation Methods

### Method 1: From Source

This method is recommended for developers or users who want the latest features.

#### Step 1: Install Python

**Windows:**
1. Download Python from [python.org](https://www.python.org/downloads/)
2. Run the installer
3. ✅ Check "Add Python to PATH"
4. Click "Install Now"

**macOS:**
```bash
# Using Homebrew
brew install python3

# Or download from python.org
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install python3 python3-pip python3-tk
```

**Linux (Fedora):**
```bash
sudo dnf install python3 python3-pip python3-tkinter
```

#### Step 2: Clone the Repository

```bash
git clone https://github.com/yourusername/steganography-app.git
cd steganography-app
```

Or download the ZIP file from GitHub and extract it.

#### Step 3: Create Virtual Environment (Optional but Recommended)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

#### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

#### Step 5: Run the Application

```bash
python steganography_app.py
```

### Method 2: Using pip

```bash
pip install steganography-app
steganography-app
```

### Method 3: Standalone Executable

Download the pre-built executable for your operating system from the [Releases](https://github.com/yourusername/steganography-app/releases) page.

**Windows:**
1. Download `SteganographyApp.exe`
2. Double-click to run
3. Windows may show a security warning - click "More info" → "Run anyway"

**macOS:**
1. Download `SteganographyApp.dmg`
2. Open the DMG file
3. Drag the app to Applications
4. First launch: Right-click → Open (due to Gatekeeper)

**Linux:**
1. Download `SteganographyApp`
2. Make it executable: `chmod +x SteganographyApp`
3. Run: `./SteganographyApp`

## Platform-Specific Instructions

### Windows

#### Installing Tkinter
Tkinter is included with Python on Windows. If you encounter issues:

```bash
# Reinstall Python and ensure Tcl/Tk is selected during installation
```

#### Setting up the environment
```bash
# Check Python installation
python --version

# Check pip
pip --version

# Install dependencies
pip install Pillow stegano
```

### macOS

#### Installing Tkinter
```bash
# Tkinter is included with Python 3 on macOS
# If issues occur, reinstall Python from python.org
```

#### Granting Permissions
The app may need permissions to access files:
1. System Preferences → Security & Privacy → Files and Folders
2. Grant permissions to the application

### Linux

#### Ubuntu/Debian
```bash
# Install all requirements
sudo apt update
sudo apt install python3 python3-pip python3-tk
pip3 install -r requirements.txt
```

#### Fedora
```bash
sudo dnf install python3 python3-pip python3-tkinter
pip3 install -r requirements.txt
```

#### Arch Linux
```bash
sudo pacman -S python python-pip tk
pip install -r requirements.txt
```

## Building from Source

To create a standalone executable:

```bash
# Install PyInstaller
pip install pyinstaller

# Run build script
python build.py

# Executable will be in dist/ folder
```

## Troubleshooting

### Common Issues

#### "No module named 'tkinter'"

**Solution:**
- **Ubuntu/Debian**: `sudo apt-get install python3-tk`
- **Fedora**: `sudo dnf install python3-tkinter`
- **macOS/Windows**: Reinstall Python from python.org

#### "Permission denied" when running

**Solution (Linux/macOS):**
```bash
chmod +x steganography_app.py
python3 steganography_app.py
```

#### "Failed to execute script"

**Solution:**
- Ensure all dependencies are installed
- Check Python version: `python --version`
- Reinstall requirements: `pip install -r requirements.txt --force-reinstall`

#### Virtual environment not activating

**Windows:**
```bash
# If execution policy error
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**macOS/Linux:**
```bash
# Ensure you're using the correct command
source venv/bin/activate  # bash/zsh
source venv/bin/activate.fish  # fish
```

#### Import errors

**Solution:**
```bash
# Reinstall dependencies
pip uninstall Pillow stegano
pip install Pillow stegano
```

### Getting Help

If you encounter issues not covered here:

1. Check [existing issues](https://github.com/yourusername/steganography-app/issues)
2. Search [discussions](https://github.com/yourusername/steganography-app/discussions)
3. Create a [new issue](https://github.com/yourusername/steganography-app/issues/new)

## Verification

After installation, verify everything works:

```bash
# Test import
python -c "import steganography_app; print('Success!')"

# Run the application
python steganography_app.py
```

You should see the password prompt window appear.

## Updating

### From Source
```bash
git pull origin main
pip install -r requirements.txt --upgrade
```

### Using pip
```bash
pip install --upgrade steganography-app
```

## Uninstallation

### From Source
```bash
# Remove the directory
rm -rf steganography-app

# Remove virtual environment if created
rm -rf venv
```

### Using pip
```bash
pip uninstall steganography-app
```

### Configuration Files
Remove configuration directory:
- **Windows**: Delete `%APPDATA%\.steganography_app`
- **macOS/Linux**: Delete `~/.steganography_app`

---

For more information, see the [README](README.md) or visit the [project homepage](https://github.com/yourusername/steganography-app).
