# Project Structure

Complete overview of the Steganography Application project structure.

## Directory Tree

```
steganography-app/
│
├── .github/                          # GitHub configuration
│   ├── workflows/
│   │   └── ci.yml                   # CI/CD pipeline configuration
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md            # Bug report template
│   │   └── feature_request.md       # Feature request template
│   └── PULL_REQUEST_TEMPLATE.md     # Pull request template
│
├── steganography_app.py              # Main application file (CORE)
├── config.py                         # Configuration settings
├── tests.py                          # Unit tests
├── build.py                          # Build script for creating executables
├── setup.py                          # Package setup for distribution
│
├── requirements.txt                  # Production dependencies
├── requirements-dev.txt              # Development dependencies
├── .gitignore                        # Git ignore rules
│
├── README.md                         # Project overview and quick start
├── LICENSE                           # MIT License
├── CHANGELOG.md                      # Version history
├── CONTRIBUTING.md                   # Contribution guidelines
├── SECURITY.md                       # Security policy and guidelines
├── INSTALL.md                        # Detailed installation instructions
├── USER_GUIDE.md                     # Complete user documentation
└── PROJECT_STRUCTURE.md              # This file
```

## File Descriptions

### Core Application Files

#### `steganography_app.py` ⭐ MAIN FILE
**Purpose**: The main application file containing all functionality.

**Key Components**:
- `SteganographyApp` class: Main application logic
- Password management (hashing, verification)
- GUI creation and management
- Image processing (hide/reveal messages)
- File operations

**Usage**:
```bash
python steganography_app.py
```

#### `config.py`
**Purpose**: Centralized configuration settings.

**Contents**:
- Application metadata (name, version, author)
- Security settings (default passwords, hashing)
- GUI configuration (colors, fonts, dimensions)
- File format definitions
- Directory path helpers

**Why it exists**: Separates configuration from logic for easier maintenance.

### Build and Distribution

#### `setup.py`
**Purpose**: Python package setup for PyPI distribution.

**Usage**:
```bash
# Install package
pip install .

# Build distribution
python setup.py sdist bdist_wheel
```

#### `build.py`
**Purpose**: Automated script to build standalone executables.

**Usage**:
```bash
python build.py
```

**What it does**:
- Cleans old build artifacts
- Runs PyInstaller with correct options
- Creates executable in `dist/` folder

#### `requirements.txt`
**Purpose**: Production dependencies.

**Contents**:
```
Pillow>=9.0.0    # Image processing
stegano>=0.11.0  # Steganography library
```

**Usage**:
```bash
pip install -r requirements.txt
```

#### `requirements-dev.txt`
**Purpose**: Development and testing dependencies.

**Includes**:
- Testing tools (pytest, coverage)
- Linting tools (pylint, flake8, black)
- Build tools (PyInstaller)
- Security tools (bandit, safety)
- Documentation tools (sphinx)

**Usage**:
```bash
pip install -r requirements-dev.txt
```

### Testing

#### `tests.py`
**Purpose**: Unit tests for the application.

**Test Coverage**:
- Password hashing
- Configuration directory creation
- File format validation
- Resource path resolution

**Usage**:
```bash
# Run tests
python -m pytest tests.py

# Run with coverage
python -m pytest tests.py --cov
```

### Documentation

#### `README.md` ⭐ START HERE
**Purpose**: Project overview and quick start guide.

**Contents**:
- Feature list
- Quick installation
- Basic usage examples
- Links to detailed docs

**Target Audience**: Everyone (first point of contact)

#### `USER_GUIDE.md`
**Purpose**: Complete user documentation.

**Contents**:
- Getting started tutorial
- Step-by-step instructions
- Tips and best practices
- Troubleshooting
- FAQ

**Target Audience**: End users

#### `INSTALL.md`
**Purpose**: Detailed installation instructions.

**Contents**:
- System requirements
- Platform-specific installation
- Multiple installation methods
- Troubleshooting installation issues

**Target Audience**: Users installing from source

#### `SECURITY.md`
**Purpose**: Security policy and guidelines.

**Contents**:
- Supported versions
- Security considerations
- Vulnerability reporting process
- Best practices

**Target Audience**: Security researchers, developers

#### `CONTRIBUTING.md`
**Purpose**: Guidelines for contributors.

**Contents**:
- How to contribute
- Code style guidelines
- Development setup
- Pull request process

**Target Audience**: Developers who want to contribute

#### `CHANGELOG.md`
**Purpose**: Version history and changes.

**Contents**:
- Version numbers
- Release dates
- Added/changed/fixed features

**Target Audience**: Users tracking updates

### GitHub Configuration

#### `.github/workflows/ci.yml`
**Purpose**: Continuous Integration pipeline.

**What it does**:
- Runs tests on multiple platforms (Windows, macOS, Linux)
- Tests multiple Python versions (3.7-3.11)
- Performs code quality checks
- Runs security scans

**Triggers**: Push and Pull Requests to main/develop branches

#### `.github/ISSUE_TEMPLATE/bug_report.md`
**Purpose**: Template for bug reports.

**Helps users**:
- Provide necessary information
- Include reproduction steps
- Specify environment details

#### `.github/ISSUE_TEMPLATE/feature_request.md`
**Purpose**: Template for feature requests.

**Guides users**:
- Describe desired feature
- Explain use case
- Consider alternatives

#### `.github/PULL_REQUEST_TEMPLATE.md`
**Purpose**: Template for pull requests.

**Ensures**:
- Clear description of changes
- Proper testing
- Code quality checklist
- Documentation updates

### Other Files

#### `.gitignore`
**Purpose**: Specifies files Git should ignore.

**Ignores**:
- Python cache files (`__pycache__`, `*.pyc`)
- Virtual environments (`venv/`, `env/`)
- Build artifacts (`dist/`, `build/`)
- IDE files (`.vscode/`, `.idea/`)
- OS files (`.DS_Store`, `Thumbs.db`)
- Application-specific (`hidden.png`, password files)

#### `LICENSE`
**Purpose**: MIT License for the project.

**Rights granted**:
- Use commercially
- Modify
- Distribute
- Private use

**Conditions**:
- Include copyright notice
- Include license text

## File Dependencies

### Core Dependencies

```
steganography_app.py
    ├── Pillow (PIL)
    ├── stegano
    ├── tkinter (built-in)
    └── standard library (os, sys, json, hashlib)
```

### Build Dependencies

```
build.py
    └── PyInstaller

setup.py
    ├── setuptools
    └── wheel
```

### Development Dependencies

```
tests.py
    ├── unittest (built-in)
    └── pytest (optional)

Linting:
    ├── pylint
    ├── flake8
    └── black

Security:
    ├── bandit
    └── safety
```

## What Files to Edit

### For Users

**Just run the app**: You only need `steganography_app.py` and `requirements.txt`

### For Developers

**Adding features**: Edit `steganography_app.py`

**Changing configuration**: Edit `config.py`

**Adding tests**: Edit `tests.py`

**Updating documentation**: Edit appropriate `.md` files

### For Maintainers

**New version release**:
1. Update `CHANGELOG.md`
2. Update version in `setup.py`
3. Update version in `config.py`
4. Create Git tag
5. Build and upload to PyPI

## Building Blocks

### Minimal Setup
To run the application, you absolutely need:
```
steganography_app.py
requirements.txt
```

### Development Setup
For development, you need:
```
steganography_app.py
config.py
tests.py
requirements.txt
requirements-dev.txt
```

### Complete Project
For GitHub repository:
```
All files in this structure
```

## Quick Reference

| Need to...                    | Edit this file...           |
|-------------------------------|----------------------------|
| Run the app                   | `steganography_app.py`     |
| Change settings               | `config.py`                |
| Change owner password         | `config.py` or `steganography_app.py` |
| Add tests                     | `tests.py`                 |
| Update user docs              | `USER_GUIDE.md`            |
| Update installation guide     | `INSTALL.md`               |
| Add features                  | `steganography_app.py`     |
| Report security issue         | See `SECURITY.md`          |
| Contribute code               | See `CONTRIBUTING.md`      |
| Build executable              | Run `build.py`             |
| Install dependencies          | `pip install -r requirements.txt` |

## Next Steps

1. **First time here?** → Read `README.md`
2. **Want to install?** → Read `INSTALL.md`
3. **Want to use the app?** → Read `USER_GUIDE.md`
4. **Want to contribute?** → Read `CONTRIBUTING.md`
5. **Found a bug?** → Check `SECURITY.md` or create an issue

## Support

For questions about project structure:
- Open a Discussion on GitHub
- Check existing documentation
- Create an issue if documentation is unclear

---

**Last Updated**: January 30, 2026
