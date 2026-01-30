"""
Build script for creating standalone executable using PyInstaller
Usage: python build.py
"""

import os
import sys
import subprocess
import shutil


def clean_build_dirs():
    """Clean up old build directories"""
    dirs_to_clean = ['build', 'dist', '__pycache__']
    for dir_name in dirs_to_clean:
        if os.path.exists(dir_name):
            print(f"Cleaning {dir_name}...")
            shutil.rmtree(dir_name)
    
    # Clean .spec files
    for file in os.listdir('.'):
        if file.endswith('.spec'):
            os.remove(file)
            print(f"Removed {file}")


def build_executable():
    """Build the executable using PyInstaller"""
    print("\nBuilding executable...")
    
    # PyInstaller command
    cmd = [
        'pyinstaller',
        '--onefile',           # Create a single executable
        '--windowed',          # Don't show console window (for GUI apps)
        '--name=SteganographyApp',  # Name of the executable
        '--clean',             # Clean cache before building
    ]
    
    # Add icon if it exists
    if os.path.exists('logo.ico'):
        cmd.extend(['--icon=logo.ico'])
    
    # Add logo files if they exist
    if os.path.exists('logo.png'):
        cmd.extend(['--add-data', 'logo.png' + os.pathsep + '.'])
    if os.path.exists('logo.jpg'):
        cmd.extend(['--add-data', 'logo.jpg' + os.pathsep + '.'])
    
    # Main script
    cmd.append('steganography_app.py')
    
    # Run PyInstaller
    try:
        subprocess.run(cmd, check=True)
        print("\n✓ Build successful!")
        print(f"Executable location: {os.path.join('dist', 'SteganographyApp')}")
    except subprocess.CalledProcessError as e:
        print(f"\n✗ Build failed: {e}")
        sys.exit(1)


def main():
    """Main build process"""
    print("=" * 50)
    print("Steganography App - Build Script")
    print("=" * 50)
    
    # Check if PyInstaller is installed
    try:
        subprocess.run(['pyinstaller', '--version'], 
                      capture_output=True, check=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("\n✗ PyInstaller not found!")
        print("Install it with: pip install pyinstaller")
        sys.exit(1)
    
    # Clean old builds
    clean_build_dirs()
    
    # Build executable
    build_executable()
    
    print("\n" + "=" * 50)
    print("Build complete!")
    print("=" * 50)


if __name__ == "__main__":
    main()
