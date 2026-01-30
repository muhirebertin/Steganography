# Quick Start Guide

Get up and running with Steganography Application in 5 minutes.

## 1. Installation (Choose One Method)

### Option A: From Source (Recommended)
```bash
# Clone repository
git clone https://github.com/yourusername/steganography-app.git
cd steganography-app

# Install dependencies
pip install -r requirements.txt

# Run
python steganography_app.py
```

### Option B: Download Executable
1. Go to [Releases](https://github.com/yourusername/steganography-app/releases)
2. Download for your OS
3. Run the executable

## 2. First-Time Setup

### Enter Owner Password
```
Default: owner123
```
⚠️ Ask your administrator if this has been changed

### Set Security Password
```
Create a strong password you'll remember
This is for daily access
```

## 3. Hide a Message (30 seconds)

```
1. Click "Open Image"
   → Select any PNG/JPG image
   
2. Type your secret message
   → In the text area
   
3. Click "Hide Data"
   → Message is now embedded
   
4. Click "Save Image"
   → Save as PNG file
   → Share this file
```

## 4. Reveal a Message (20 seconds)

```
1. Click "Open Image"
   → Select image with hidden message
   
2. Click "Show Data"
   → Message appears in text area
   
3. Read your secret message!
```

## 5. Best Practices

✅ **DO**:
- Use PNG format for best results
- Save hidden messages as PNG
- Use large images (1000x1000+)
- Test before sharing

❌ **DON'T**:
- Post images with secrets on social media
- Edit images after hiding messages
- Use tiny images
- Save as heavily compressed JPG

## Example Workflow

```bash
# You have a secret to share
Secret: "Meet at cafe, 3pm tomorrow"

# Hide it
1. Open: vacation_photo.jpg
2. Type: "Meet at cafe, 3pm tomorrow"
3. Hide Data
4. Save: vacation_photo_edited.png

# Share
Send vacation_photo_edited.png to your friend

# Your friend reveals
1. Open: vacation_photo_edited.png
2. Show Data
3. Read: "Meet at cafe, 3pm tomorrow"
```

## Troubleshooting

### Problem: "No module named 'tkinter'"
```bash
# Ubuntu/Debian
sudo apt-get install python3-tk

# Fedora
sudo dnf install python3-tkinter

# macOS
brew install python-tk
```

### Problem: "Failed to open image"
- Ensure file is PNG, JPG, or JPEG
- Try converting to PNG
- Check file isn't corrupted

### Problem: "No hidden message found"
- Verify correct image
- Check if image was edited
- Ensure saved as PNG (not JPG)

### Problem: "Forgot password"
Delete config directory and restart:
```bash
# Windows
rmdir /s %APPDATA%\.steganography_app

# macOS/Linux
rm -rf ~/.steganography_app
```

## Need More Help?

📖 **Detailed Guide**: See `USER_GUIDE.md`

📦 **Installation Issues**: See `INSTALL.md`

🐛 **Found a Bug**: Create an issue on GitHub

💬 **Questions**: Start a discussion on GitHub

## Security Warning

⚠️ **Important**: 
- Change default owner password before production use
- Don't rely solely on steganography for highly sensitive data
- Consider encrypting messages before hiding
- Images shared on social media will lose hidden messages

## What's Next?

1. ✅ Successfully hide and reveal messages
2. 📖 Read the full [User Guide](USER_GUIDE.md)
3. 🔐 Review [Security Guidelines](SECURITY.md)
4. 🚀 Explore advanced features

---

**Ready to go?** Run the app and start hiding secrets! 🕵️

**Questions?** Check out our [FAQ in the User Guide](USER_GUIDE.md#faq)
