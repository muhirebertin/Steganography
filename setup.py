from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="steganography-app",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="A secure steganography application to hide messages in images",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/steganography-app",
    project_urls={
        "Bug Tracker": "https://github.com/yourusername/steganography-app/issues",
        "Documentation": "https://github.com/yourusername/steganography-app#readme",
        "Source Code": "https://github.com/yourusername/steganography-app",
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Security :: Cryptography",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: OS Independent",
    ],
    packages=find_packages(),
    python_requires=">=3.7",
    install_requires=[
        "Pillow>=9.0.0",
        "stegano>=0.11.0",
    ],
    entry_points={
        "console_scripts": [
            "steganography-app=steganography_app:main",
        ],
    },
)
