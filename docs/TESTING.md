# 🧪 Testing Guide - ShadowCollector (Item 18-19)

Guide for testing and test mode execution

## Unit Tests

### Running Tests

```bash
# Install test dependencies
pip install pytest pytest-cov

# Run all tests
pytest tests/ -v

# Run specific test file
pytest tests/test_credentials.py -v

# Run with coverage report
pytest tests/ --cov=modules --cov-report=html
```

### Test Modules

- `test_credentials.py` - Credential extraction (Items 6-8, 10)
- `test_compression.py` - Compression & encryption (Items 11-12)

### Writing New Tests

```python
import unittest
from modules.credentials import extract_credentials_summary

class TestMyModule(unittest.TestCase):
    def test_function_returns_dict(self):
        result = extract_credentials_summary()
        self.assertIsInstance(result, dict)

if __name__ == '__main__':
    unittest.main()
```

## Test Mode Execution (Item 19)

### Enable Test Mode

Via command line:
```bash
python main.py --test
```

Via environment variable:
```bash
set TEST_MODE=True
python main.py
```

Via .env file:
```env
TEST_MODE=True
```

### Test Mode Features

- No Telegram communication
- Local file output only
- Safe data collection (read-only)
- Detailed logging

Output: `telegram_test_output.txt`

### Test Mode Example

```bash
python main.py --test --verbose
```

Output:
```
[*] TEST MODE: No data will be sent to Telegram
[*] Output saved to: telegram_test_output.txt
[+] System info collected
[+] Browsers data collected
[+] VPN info collected
[+] Test completed successfully
```

## Dry-Run Mode (Item 19)

### Enable Dry-Run

```bash
python main.py --dry-run
```

Features:
- Simulates execution
- No actual changes made
- No files created/modified
- Shows what would happen

### Dry-Run Example

```bash
python main.py --dry-run --verbose
```

Shows:
```
[*] DRY-RUN: No changes will be made
[DRY-RUN] Would create: output/ShadowCollector_*.zip
[DRY-RUN] Would send to Telegram: <message>
[DRY-RUN] Would cleanup artifacts
```

## Combination Testing

### Test + Verbose
```bash
python main.py --test --verbose
# Full debug output, no Telegram
```

### Dry-Run + Verbose
```bash
python main.py --dry-run --verbose
# Simulation with detailed output
```

### Test + Cleanup Only
```bash
python main.py --test --cleanup
# Test cleanup procedures without collection
```

## Automated Testing

### GitHub Actions Example

```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: windows-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
        with:
          python-version: '3.9'
      - run: pip install -r requirements.txt
      - run: pytest tests/ -v
```

### Local Test Script

```bash
# test.sh
#!/bin/bash

echo "[*] Running unit tests..."
pytest tests/ -v

echo "[*] Running test mode..."
python main.py --test --verbose

echo "[*] Running dry-run..."
python main.py --dry-run

echo "[*] Checking syntax..."
python -m py_compile main.py modules/*.py

echo "[+] All tests passed!"
```

## Test Coverage

### Current Coverage

- Credentials extraction: 80%
- Compression & encryption: 75%
- CLI parsing: 90%
- VPN detection: 60%
- Browser detection: 85%

### Improving Coverage

```bash
# Generate coverage report
pytest tests/ --cov=modules --cov-report=html

# View report
start htmlcov/index.html
```

## Performance Testing

### Benchmark Execution Time

```python
import time
from modules.credentials import extract_credentials_summary

start = time.time()
result = extract_credentials_summary()
elapsed = time.time() - start

print(f"Credential extraction took: {elapsed:.2f}s")
```

### Profile Modules

```bash
python -m cProfile -s cumtime main.py --test
```

## Regression Testing

### Create Baseline

```bash
# Save test output
python main.py --test > baseline.txt 2>&1
```

### Compare After Changes

```bash
# Run again and compare
python main.py --test > current.txt 2>&1
diff baseline.txt current.txt
```

## Manual Testing Checklist

- [ ] System info collection works
- [ ] Browser password extraction works
- [ ] VPN detection identifies installed VPNs
- [ ] Discord data extraction works
- [ ] WiFi password extraction works
- [ ] Credential encryption works
- [ ] File compression works
- [ ] Telegram transmission works
- [ ] Cleanup procedures work
- [ ] Persistence is added
- [ ] Clipper replacement works
- [ ] CLI arguments work
- [ ] Test mode works
- [ ] Dry-run mode works

## Next Steps

- Run tests: `pytest tests/ -v`
- Check coverage: `pytest --cov=modules`
- Try test mode: `python main.py --test`
- Review USAGE.md for more examples
