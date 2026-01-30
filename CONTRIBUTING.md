# Contributing to Steganography Application

First off, thank you for considering contributing to this project! It's people like you that make this tool better for everyone.

## Code of Conduct

By participating in this project, you agree to maintain a respectful and inclusive environment for all contributors.

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check the existing issues to avoid duplicates. When you create a bug report, include as many details as possible:

- **Use a clear and descriptive title**
- **Describe the exact steps to reproduce the problem**
- **Provide specific examples** (code snippets, screenshots, etc.)
- **Describe the behavior you observed** and what you expected to see
- **Include details about your environment** (OS, Python version, etc.)

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, include:

- **Use a clear and descriptive title**
- **Provide a detailed description** of the suggested enhancement
- **Explain why this enhancement would be useful**
- **List any alternative solutions** you've considered

### Pull Requests

1. Fork the repo and create your branch from `main`
2. If you've added code, add tests if applicable
3. Ensure your code follows the existing style
4. Update documentation as needed
5. Write a clear commit message

## Development Setup

```bash
# Clone your fork
git clone https://github.com/yourusername/steganography-app.git
cd steganography-app

# Create virtual environment
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Install dependencies
pip install -r requirements.txt
```

## Style Guidelines

### Python Code Style

- Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- Use meaningful variable names
- Add docstrings to functions and classes
- Keep functions focused and modular
- Add comments for complex logic

### Git Commit Messages

- Use the present tense ("Add feature" not "Added feature")
- Use the imperative mood ("Move cursor to..." not "Moves cursor to...")
- Limit the first line to 72 characters
- Reference issues and pull requests liberally

Example:
```
Add feature to export messages as text files

- Implement export_message() method
- Add export button to GUI
- Update documentation

Fixes #123
```

## Testing

Before submitting a pull request, test your changes:

```bash
# Run the application
python steganography_app.py

# Test core functionality:
# 1. Password protection
# 2. Image loading
# 3. Message hiding
# 4. Message revealing
# 5. Image saving
```

## Project Structure

```
steganography-app/
├── steganography_app.py  # Main application
├── requirements.txt      # Dependencies
├── README.md            # User documentation
├── CONTRIBUTING.md      # This file
└── LICENSE             # MIT License
```

## Questions?

Feel free to open an issue with your question or reach out to the maintainers.

Thank you for contributing! 🎉
