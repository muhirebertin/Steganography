# Security Policy

## Supported Versions

Currently supported versions with security updates:

| Version | Supported          |
| ------- | ------------------ |
| 1.0.x   | :white_check_mark: |

## Security Considerations

### Password Security

- **Default Password**: The application ships with a default owner password (`owner123`). **You MUST change this before deployment**.
- **Password Storage**: Passwords are hashed using SHA-256 before storage. However, for maximum security, consider implementing:
  - Salt for password hashing
  - More robust hashing algorithms (e.g., bcrypt, argon2)
  - Key derivation functions (KDF)

### Steganography Limitations

- **Detection**: LSB steganography can be detected using steganalysis tools
- **No Encryption**: Messages are hidden but not encrypted by default
- **Image Integrity**: Any modification to the image may destroy the hidden message
- **Size Limits**: Message size is limited by image dimensions

### Recommended Security Practices

1. **Change Default Password**
   ```python
   # In steganography_app.py, change:
   self.predefined_owner_password = "your_secure_password_here"
   ```

2. **Encrypt Messages Before Hiding**
   - Consider adding encryption layer before steganography
   - Use libraries like `cryptography` for AES encryption

3. **Secure File Handling**
   - Delete original images after hiding messages if they contain sensitive data
   - Use secure deletion methods for temporary files

4. **Access Control**
   - Limit access to the configuration directory
   - Set appropriate file permissions on password storage

## Reporting a Vulnerability

We take security seriously. If you discover a security vulnerability, please follow these steps:

### How to Report

1. **DO NOT** open a public issue
2. Email security concerns to: [your.email@example.com]
3. Include:
   - Description of the vulnerability
   - Steps to reproduce
   - Potential impact
   - Suggested fix (if any)

### What to Expect

- **Initial Response**: Within 48 hours
- **Status Update**: Within 7 days
- **Fix Timeline**: Varies based on severity
  - Critical: 1-7 days
  - High: 7-30 days
  - Medium: 30-90 days
  - Low: Next release cycle

### Disclosure Policy

- We will acknowledge receipt of your vulnerability report
- We will confirm the vulnerability and determine its severity
- We will release a fix as soon as possible
- We will publicly disclose the vulnerability after a fix is released
- We will credit you for the discovery (unless you prefer to remain anonymous)

## Security Best Practices for Users

### For Regular Users

1. **Use Strong Passwords**
   - Use unique, complex passwords for both owner and security passwords
   - Never share your passwords
   - Change passwords regularly

2. **Keep Software Updated**
   - Update to the latest version when available
   - Check for security updates regularly

3. **Secure Your Environment**
   - Use this application on trusted devices
   - Keep your operating system updated
   - Use antivirus software

### For Developers

1. **Code Review**
   - Review code changes for security implications
   - Use static analysis tools
   - Follow secure coding practices

2. **Dependency Management**
   - Keep dependencies updated
   - Monitor for security advisories
   - Use `pip-audit` or similar tools

3. **Testing**
   - Test password protection mechanisms
   - Validate input handling
   - Test file operation security

## Known Limitations

1. **Steganography Detection**: LSB steganography is detectable with proper tools
2. **No Built-in Encryption**: Messages are hidden but not encrypted
3. **Password Reset**: Requires manual deletion of config files
4. **Single User**: Designed for single-user scenarios

## Future Security Enhancements

- [ ] Implement bcrypt/argon2 for password hashing
- [ ] Add message encryption before hiding
- [ ] Implement secure password reset mechanism
- [ ] Add two-factor authentication option
- [ ] Implement secure audit logging
- [ ] Add file integrity checking

## Security Resources

- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [Python Security Best Practices](https://python.readthedocs.io/en/stable/library/security_warnings.html)
- [Steganography Security](https://en.wikipedia.org/wiki/Steganography#Security)

## Contact

For security-related questions or concerns:
- Email: [your.email@example.com]
- GitHub: [Create a private security advisory](https://github.com/yourusername/steganography-app/security/advisories/new)

---

**Last Updated**: January 30, 2026
