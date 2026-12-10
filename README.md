
# FileWatch - File Integrity Monitor

## Week 1: Python File Hashing

### Legal & Ethical Note
Scanning or attacking systems you do not own or have written permission to test is illegal and unethical.

This tool only monitors my own test_folder.

### What it does
FileWatch calculates SHA-256 hashes of files using Python's hashlib library.

It demonstrates how changing even one character in a file produces a different hash.

### Features
- SHA-256 file hashing
- Binary file reading
- 4096-byte chunk processing
- Error handling for unreadable or missing files
- Multiple file scanning

### Requirements
- Python 3
- Kali Linux or another operating system

### Usage

Run the program:

```bash
python3 filewatch.py
```

### Demo Results
Original content:
Hello Cybersecurity

Modified content:
Hello Cybersecurity!

The SHA-256 hash changed after modifying the file.

### Verification

Compare the Python result with:

```bash
sha256sum test_folder/file1.txt
```

Both results should match.

### SHA-256 vs SHA-1
SHA-1 is no longer recommended for security-sensitive applications because practical collision attacks exist.

SHA-256 belongs to the SHA-2 family and is a stronger choice for modern file integrity verification.

### Project
FileWatch - Week 1 Cybersecurity Internship
