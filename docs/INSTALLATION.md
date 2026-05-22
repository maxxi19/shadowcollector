# 📦 Installation Guide - ShadowCollector

Complete installation and setup instructions for ShadowCollector v2.0

## Requirements

- **Windows 10/11** (64-bit)
- **Python 3.8+**
- Administrator privileges (recommended)
- Internet connection (for initial setup)

## Step-by-Step Installation

### 1. Download & Extract

```bash
# Clone or download the repository
git clone <repository-url> shadowcollector
cd shadowcollector
```

### 2. Create Virtual Environment

```bash
# Create venv (recommended for isolation)
python -m venv .venv

# Activate venv
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
# Upgrade pip
python -m pip install --upgrade pip

# Install all requirements
pip install -r requirements.txt
```

**Key dependencies:**
- `requests` - HTTP communication
- `cryptography` - AES-256 encryption
- `pywin32` - Windows API access
- `py7zr` - 7z compression (optional)

### 4. Configuration

Create `.env` file in project root:

```bash
# Copy example
copy .env.example .env

# Edit with your credentials
notepad .env
```

**Required variables:**
```env
TELEGRAM_TOKEN=<your-bot-token>
TELEGRAM_CHAT_ID=<your-chat-id>
```

### 5. Test Run

```bash
# Test mode (no Telegram send)
python main.py --test --verbose

# Dry-run (simulate without changes)
python main.py --dry-run --verbose
```

### 6. Build Executable (Optional)

```bash
# Generate standalone EXE
python build_exe.py

# Select option 1 (Build Standard)
# Output: dist/WindowsUpdate.exe
```

## Troubleshooting

### Permission Denied Errors
- Run as Administrator
- Check file permissions in output folder
- Disable antivirus temporarily during first run

### Module Import Errors
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Check Python version: `python --version` (should be 3.8+)
- Verify venv is activated

### Telegram Errors
- Verify `TELEGRAM_TOKEN` and `TELEGRAM_CHAT_ID` in `.env`
- Test connection: `python -c "import requests; requests.get('https://api.telegram.org')"`
- Check firewall/proxy settings

### Browser Data Extraction Issues
- Close browsers before running
- Run as Administrator
- Check if browsers are locked: use `--retry` mode

## Verification

After installation, verify everything works:

```bash
# Check modules load correctly
python -c "from modules import *; print('✓ All modules imported')"

# Run syntax check
python -m py_compile main.py modules/*.py

# Run tests (if installed)
python -m pytest tests/ -v
```

## Security Notes

- Store `.env` in secure location
- Don't commit `.env` to version control
- Use unique Telegram bot for each deployment
- Regularly update dependencies: `pip install --upgrade -r requirements.txt`

## Next Steps

- Read [CONFIGURATION.md](CONFIGURATION.md) for detailed settings
- See [USAGE.md](USAGE.md) for execution examples
- Check [TROUBLESHOOTING.md](TROUBLESHOOTING.md) for common issues
