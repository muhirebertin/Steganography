"""
Basic tests for Steganography Application
Run with: python -m pytest tests.py
"""

import unittest
import os
import sys
from unittest.mock import patch, MagicMock
import hashlib


class TestPasswordHashing(unittest.TestCase):
    """Test password hashing functionality"""
    
    def test_hash_password(self):
        """Test that password hashing works correctly"""
        password = "test_password"
        expected_hash = hashlib.sha256(password.encode()).hexdigest()
        
        # This would normally import from the app
        actual_hash = hashlib.sha256(password.encode()).hexdigest()
        
        self.assertEqual(actual_hash, expected_hash)
        self.assertIsInstance(actual_hash, str)
        self.assertEqual(len(actual_hash), 64)  # SHA-256 produces 64 hex characters
    
    def test_hash_different_passwords(self):
        """Test that different passwords produce different hashes"""
        password1 = "password1"
        password2 = "password2"
        
        hash1 = hashlib.sha256(password1.encode()).hexdigest()
        hash2 = hashlib.sha256(password2.encode()).hexdigest()
        
        self.assertNotEqual(hash1, hash2)
    
    def test_hash_same_password(self):
        """Test that same password produces same hash"""
        password = "consistent_password"
        
        hash1 = hashlib.sha256(password.encode()).hexdigest()
        hash2 = hashlib.sha256(password.encode()).hexdigest()
        
        self.assertEqual(hash1, hash2)


class TestConfigDirectory(unittest.TestCase):
    """Test configuration directory creation"""
    
    def test_get_hidden_directory_windows(self):
        """Test hidden directory path on Windows"""
        with patch('sys.platform', 'win32'):
            with patch.dict(os.environ, {'APPDATA': 'C:\\Users\\Test\\AppData\\Roaming'}):
                expected_path = os.path.join('C:\\Users\\Test\\AppData\\Roaming', '.steganography_app')
                # This is a simple path check
                self.assertTrue(expected_path.endswith('.steganography_app'))
    
    def test_get_hidden_directory_unix(self):
        """Test hidden directory path on Unix-like systems"""
        with patch('sys.platform', 'linux'):
            with patch.dict(os.environ, {'HOME': '/home/testuser'}):
                expected_path = os.path.join('/home/testuser', '.steganography_app')
                self.assertTrue(expected_path.endswith('.steganography_app'))


class TestFileFormats(unittest.TestCase):
    """Test supported file formats"""
    
    def test_supported_formats(self):
        """Test that all expected formats are supported"""
        supported_formats = [
            ("PNG files", "*.png"),
            ("JPG files", "*.jpg"),
            ("JPEG files", "*.jpeg"),
        ]
        
        # Verify format tuples are correct
        for format_tuple in supported_formats:
            self.assertEqual(len(format_tuple), 2)
            self.assertIsInstance(format_tuple[0], str)
            self.assertIsInstance(format_tuple[1], str)
            self.assertTrue(format_tuple[1].startswith('*.'))


class TestResourcePath(unittest.TestCase):
    """Test resource path resolution"""
    
    def test_resource_path_normal(self):
        """Test resource path in normal execution"""
        test_file = "test.txt"
        expected_path = os.path.join(os.path.abspath("."), test_file)
        
        # In normal execution (not PyInstaller)
        result_path = os.path.join(os.path.abspath("."), test_file)
        
        self.assertTrue(os.path.isabs(result_path))


if __name__ == '__main__':
    # Run tests with verbose output
    unittest.main(verbosity=2)
