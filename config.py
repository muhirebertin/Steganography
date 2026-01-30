"""
Configuration file for Steganography Application
"""

import os
import sys


class Config:
    """Application configuration settings"""
    
    # Application Information
    APP_NAME = "Steganography Application"
    APP_VERSION = "1.0.0"
    APP_AUTHOR = "Your Name"
    
    # Security Settings
    OWNER_PASSWORD = "owner123"  # CHANGE THIS IN PRODUCTION!
    PASSWORD_HASH_ALGORITHM = "sha256"
    
    # File Settings
    SUPPORTED_IMAGE_FORMATS = [
        ("PNG files", "*.png"),
        ("JPG files", "*.jpg"),
        ("JPEG files", "*.jpeg"),
        ("All files", "*.*")
    ]
    DEFAULT_SAVE_FORMAT = ".png"
    
    # GUI Settings
    WINDOW_TITLE = "Steganography - Let The Secret Remain The Secret"
    WINDOW_GEOMETRY = "700x500+250+180"
    WINDOW_RESIZABLE = False
    
    # Color Scheme
    COLORS = {
        'background': '#2f4155',
        'secondary_bg': '#2d4155',
        'foreground': '#fcbfbc',
        'frame_bg': 'black',
        'text_bg': '#fcbfbc',
        'text_fg': 'black',
    }
    
    # Font Settings
    FONTS = {
        'title': 'arial 20 bold',
        'subtitle': 'papyrus 14 bold',
        'button': 'arial 14 bold',
        'text': 'Roboto 12',
    }
    
    # Directory Settings
    @staticmethod
    def get_config_dir():
        """Get the configuration directory based on the operating system"""
        if sys.platform == 'win32':
            config_dir = os.path.join(os.getenv('APPDATA'), '.steganography_app')
        else:
            config_dir = os.path.join(os.getenv('HOME'), '.steganography_app')
        
        if not os.path.exists(config_dir):
            os.makedirs(config_dir)
        
        return config_dir
    
    # File paths
    @property
    def owner_password_file(self):
        return os.path.join(self.get_config_dir(), "owner_password.json")
    
    @property
    def security_password_file(self):
        return os.path.join(self.get_config_dir(), "security_password.json")


# Create a singleton instance
config = Config()
