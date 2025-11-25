# Publishing to PyPI

This guide explains how to publish the `mineru-rag` package to PyPI using modern Python packaging standards.

## Prerequisites

1. Create accounts on:
   - [PyPI](https://pypi.org/account/register/) (for production)
   - [TestPyPI](https://test.pypi.org/account/register/) (for testing)

2. Install required tools:
```bash
pip install build twine
```

3. Configure authentication (choose one method):

### Method 1: API Token (Recommended)

1. Generate API token on PyPI:
   - Go to https://pypi.org/manage/account/token/
   - Create a new API token (scope: "Entire account" or "Project: mineru-rag")
   - Copy the token (starts with `pypi-`)

2. Use token when uploading:
```bash
# Upload to PyPI (will prompt for username and token)
python -m twine upload dist/*
# Username: __token__
# Password: pypi-xxxxxxxxxxxxx (your API token)
```

### Method 2: Environment Variables

Set environment variables:
```bash
# Windows PowerShell
$env:TWINE_USERNAME="__token__"
$env:TWINE_PASSWORD="pypi-xxxxxxxxxxxxx"

# Windows CMD
set TWINE_USERNAME=__token__
set TWINE_PASSWORD=pypi-xxxxxxxxxxxxx

# Linux/Mac
export TWINE_USERNAME="__token__"
export TWINE_PASSWORD="pypi-xxxxxxxxxxxxx"
```

### Method 3: .pypirc File (Local only, not for CI/CD)

Create `~/.pypirc` (or `%USERPROFILE%\.pypirc` on Windows):
```ini
[pypi]
username = __token__
password = pypi-xxxxxxxxxxxxx

[testpypi]
username = __token__
password = pypi-xxxxxxxxxxxxx
```

**Note**: For TestPyPI, create a separate token at https://test.pypi.org/manage/account/token/

## Build the Package

1. Clean previous builds:
```bash
# Windows
rmdir /s /q dist build *.egg-info 2>nul

# Linux/Mac
rm -rf dist/ build/ *.egg-info
```

2. Build the package:
```bash
python -m build
```

This creates:
- `dist/mineru_rag-0.1.0.tar.gz` (source distribution)
- `dist/mineru_rag-0.1.0-py3-none-any.whl` (wheel distribution)

## Test on TestPyPI

1. Upload to TestPyPI:
```bash
python -m twine upload --repository testpypi dist/*
```

2. Test installation:
```bash
pip install --index-url https://test.pypi.org/simple/ mineru-rag
```

## Publish to PyPI

1. **Configure authentication** (see Prerequisites section above)

2. Upload to PyPI:
```bash
python -m twine upload dist/*
```
If not using environment variables or .pypirc, you'll be prompted:
- Username: `__token__`
- Password: `pypi-xxxxxxxxxxxxx` (your API token)

3. Verify installation:
```bash
pip install mineru-rag
```

## Troubleshooting

### 403 Forbidden / Invalid authentication

- Ensure you're using `__token__` as username (not your PyPI username)
- Verify your API token is correct and not expired
- Check token scope includes the project you're uploading
- For TestPyPI, use a TestPyPI token (different from PyPI token)

### Token Security

- Never commit tokens to git
- Use environment variables or .pypirc (add to .gitignore)
- Rotate tokens regularly
- Use project-scoped tokens when possible

## Version Management

Before publishing a new version:

1. Update version in `pyproject.toml`:
```toml
version = "0.1.1",  # Increment version
```

2. Update `__version__` in `mineru_rag/__init__.py`:
```python
__version__ = "0.1.1"
```

3. Update CHANGELOG.md (if you have one)

4. Commit and tag:
```bash
git add .
git commit -m "Release v0.1.1"
git tag v0.1.1
git push origin main --tags
```

## Notes

- Use TestPyPI for testing before publishing to production PyPI
- PyPI package names must be unique and cannot be reused
- Once published, you cannot delete a version, only add new ones
- Consider using `.pypirc` file for credentials (not recommended for CI/CD)
- The project uses `pyproject.toml` (PEP 517/518) which is the modern standard

