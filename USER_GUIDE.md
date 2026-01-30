# User Guide

Complete guide for using the Steganography Application.

## Table of Contents
1. [Getting Started](#getting-started)
2. [First-Time Setup](#first-time-setup)
3. [Hiding Messages](#hiding-messages)
4. [Revealing Messages](#revealing-messages)
5. [Tips and Best Practices](#tips-and-best-practices)
6. [Troubleshooting](#troubleshooting)
7. [FAQ](#faq)

## Getting Started

### What is Steganography?

Steganography is the practice of hiding secret messages within ordinary files. This application allows you to:
- Hide text messages inside image files
- Retrieve hidden messages from images
- Protect your application with password security

Unlike encryption which makes messages unreadable, steganography makes messages invisible - the image appears completely normal to the casual observer.

### System Requirements

- Any modern computer (Windows, macOS, or Linux)
- Python 3.7 or higher (for source installation)
- ~50MB of free disk space

## First-Time Setup

### Step 1: Launch the Application

Run the application by:
- Double-clicking the executable, or
- Running `python steganography_app.py` from terminal

### Step 2: Owner Password

On first launch, you'll see this prompt:

```
Enter the owner password:
```

**Default password**: `owner123`

⚠️ **Security Note**: The developer should change this default password before distribution. If you received this application from someone else, ask them for the owner password.

### Step 3: Security Password

Next, create your daily access password:

```
Enter a security password for daily access:
```

**Tips for a strong password**:
- Use at least 12 characters
- Mix uppercase, lowercase, numbers, and symbols
- Don't use dictionary words
- Don't reuse passwords from other accounts

**Remember this password!** You'll need it every time you open the application.

### Step 4: Main Interface

After setup, you'll see the main interface with four sections:

```
┌─────────────────────────────────────────────┐
│  Your Message Your Privacy                  │
│  STEGANOGRAPHY                              │
├──────────────────┬──────────────────────────┤
│                  │                          │
│  Image Preview   │    Message Text Area     │
│                  │                          │
├──────────────────┼──────────────────────────┤
│ Open | Save      │  Hide Data | Show Data   │
└──────────────────┴──────────────────────────┘
```

## Hiding Messages

### Step-by-Step Guide

#### 1. Select an Image

Click **"Open Image"** button:
- Browse to your image file
- Supported formats: PNG, JPG, JPEG
- The image will appear in the preview area

**Best images for steganography**:
- PNG format (best quality preservation)
- Larger images (more space for messages)
- Complex images with lots of detail
- Avoid heavily compressed JPEGs

#### 2. Write Your Message

In the text area on the right:
- Type your secret message
- Any text is supported
- No length limit (but very long messages may fail on small images)

**Example messages**:
```
Meeting at sunset, north gate.
Password: SecurePass2024!
Account: 1234-5678-9012
```

#### 3. Hide the Data

Click **"Hide Data"** button:
- The message will be embedded in the image
- You'll see a success message
- The original image remains unchanged in memory

#### 4. Save the Image

Click **"Save Image"** button:
- Choose where to save the new image
- Give it a filename (e.g., `photo_with_secret.png`)
- **Always use PNG format** to preserve the hidden message

⚠️ **Important**: The saved image contains your hidden message. The original image is unchanged.

### Example Workflow

```
1. Open: vacation_photo.jpg
2. Type: "The treasure is buried at 40.7128°N, 74.0060°W"
3. Hide Data → Success!
4. Save: vacation_photo_secret.png
5. Share vacation_photo_secret.png with your contact
```

## Revealing Messages

### Step-by-Step Guide

#### 1. Open the Image

Click **"Open Image"** button:
- Select the image with the hidden message
- The image will display in the preview

#### 2. Reveal the Message

Click **"Show Data"** button:
- The hidden message will appear in the text area
- If no message is found, you'll see a notification

### Example Workflow

```
1. Receive: vacation_photo_secret.png
2. Open Image: vacation_photo_secret.png
3. Show Data → Message appears!
4. Read: "The treasure is buried at 40.7128°N, 74.0060°W"
```

## Tips and Best Practices

### Security Tips

1. **Delete Original Images**
   - After hiding a message, delete the original if it's sensitive
   - Keep only the version with the hidden message

2. **Use Secure Communication**
   - Share images through encrypted channels
   - Don't post images with secrets on public social media

3. **Test Before Sharing**
   - After hiding, test revealing the message
   - Ensure the message is correct before sending

4. **Password Protection**
   - Use a strong security password
   - Don't share your password
   - Change it regularly

### Image Selection Tips

1. **Best Formats**
   - **PNG**: Best quality, lossless compression
   - **JPG**: Acceptable, but may lose data with heavy compression
   - **Avoid**: Heavily compressed or small images

2. **Image Size**
   - Larger images = more space for messages
   - Minimum recommended: 500x500 pixels
   - Ideal: 1000x1000 or larger

3. **Image Content**
   - Complex images work best (landscapes, crowds, textures)
   - Avoid: Solid colors, simple graphics

### Message Tips

1. **Message Length**
   - Keep messages concise when possible
   - Very long messages need very large images
   - Test with your specific image

2. **Message Format**
   - Plain text works best
   - Special characters are supported
   - Unicode is supported

3. **Sensitive Information**
   - Consider encrypting sensitive data first
   - Use code words or references
   - Don't include identifying information

## Troubleshooting

### Common Issues

#### "Failed to open image"

**Causes**:
- Unsupported format
- Corrupted file
- Insufficient permissions

**Solutions**:
- Convert image to PNG or JPG
- Try a different image
- Check file permissions

#### "Failed to hide message"

**Causes**:
- Message too long for image
- Image too small
- File permission issues

**Solutions**:
- Use a larger image
- Shorten your message
- Ensure write permissions

#### "No hidden message found"

**Causes**:
- Image doesn't contain a message
- Image was modified after hiding
- Wrong image selected

**Solutions**:
- Verify you have the correct image
- Check if image was edited or resaved
- Ask sender to resend original

#### Password Issues

**Forgot security password**:
1. Close the application
2. Delete configuration directory:
   - Windows: `%APPDATA%\.steganography_app`
   - macOS/Linux: `~/.steganography_app`
3. Restart and set new password

**Note**: This will require the owner password again.

### Image Quality Issues

**Message lost after saving**:
- Always save as PNG
- Don't re-compress the image
- Don't edit the image in photo editors

**Image looks different**:
- Minimal changes are normal
- Changes should be imperceptible
- If visible changes occur, use higher quality PNG

## FAQ

### General Questions

**Q: Is this secure?**
A: Steganography provides security through obscurity. For maximum security, encrypt messages before hiding them.

**Q: Can anyone find the hidden message?**
A: With the right tools, steganography can be detected. Don't rely solely on steganography for highly sensitive information.

**Q: What file formats work best?**
A: PNG is best because it's lossless. JPG can work but may lose data with compression.

**Q: How much text can I hide?**
A: It depends on image size. Roughly: 1000x1000 pixel image = ~100KB of text.

### Technical Questions

**Q: How does it work?**
A: The application uses LSB (Least Significant Bit) steganography, modifying the least significant bits of pixel values to encode text.

**Q: Will sharing on social media preserve the message?**
A: No! Social media platforms often re-compress images, destroying hidden messages.

**Q: Can I hide files instead of text?**
A: This version only supports text. File hiding requires additional development.

**Q: Is the message encrypted?**
A: No, messages are hidden but not encrypted. Consider encrypting sensitive data first.

### Usage Questions

**Q: Can I use the same image multiple times?**
A: Yes, but each new message will replace the previous one.

**Q: Can I hide multiple messages in one image?**
A: No, each image can contain one message. The last hidden message replaces any previous one.

**Q: What happens to the original image?**
A: The original file is never modified. You create a new image with the hidden message.

**Q: Can I share images via email?**
A: Yes, but use attachments (not inline images) and don't let email clients compress them.

## Advanced Usage

### Combining with Encryption

For maximum security, encrypt your message before hiding it:

```
1. Encrypt your message using encryption tool
2. Copy encrypted text
3. Hide encrypted text in image
4. Share image

Recipient:
1. Reveal message from image
2. Decrypt using same encryption tool
```

### Batch Processing

Currently not supported, but you can:
- Process multiple images one at a time
- Create a script for automation (requires programming knowledge)

### Using with Other Tools

Compatible workflow:
1. Encrypt with GPG/PGP
2. Hide with this application
3. Share via secure channel

## Getting Help

If you need help:

1. Check this user guide
2. Review [FAQ](#faq)
3. Check [Troubleshooting](#troubleshooting)
4. Visit GitHub Issues
5. Contact support

## Keyboard Shortcuts

- **Ctrl+O**: Open Image (not implemented yet)
- **Ctrl+S**: Save Image (not implemented yet)
- **Ctrl+H**: Hide Data (not implemented yet)
- **Ctrl+R**: Reveal Data (not implemented yet)

## Updates

To get the latest version:
1. Check releases on GitHub
2. Download new version
3. Your settings will be preserved

---

**Need more help?** Visit: https://github.com/yourusername/steganography-app

**Report a bug**: https://github.com/yourusername/steganography-app/issues
