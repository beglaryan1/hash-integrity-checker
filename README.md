# Hash Integrity Checker

Simple Python cybersecurity tool for calculating and verifying file hashes.

This project is beginner-friendly and demonstrates basic file integrity checking, which is useful in SOC workflows, malware analysis basics, and incident response.

## Features

- Calculates MD5 hash
- Calculates SHA1 hash
- Calculates SHA256 hash
- Verifies a file against an expected SHA256 hash
- Works with any local file
- Prints a clean terminal report

## Built With

- Python
- hashlib
- File handling

## Project Structure

```text
hash-integrity-checker/
|-- README.md
|-- hash_checker.py
`-- sample.txt
```

## How To Run

Calculate hashes for a file:

```bash
python hash_checker.py sample.txt
```

Verify a file with an expected SHA256 hash:

```bash
python hash_checker.py sample.txt 315f5bdb76d078c43b8ac0064e4a0164612b1fce77bdbd95b43159c451a184c4
```

## Example Output

```text
===== HASH INTEGRITY REPORT =====
File: sample.txt

MD5:    5eb63bbbe01eeed093cb22bb8f5acdc3
SHA1:   2aae6c35c94fcfb415dbe95f408b9ce91ee846ed
SHA256: b94d27b9934d3e08a52e52d7da7dabfadeb4da6c8f7ace2efcde9

Integrity check: PASSED
```

## Future Improvements

- Save reports to JSON
- Scan multiple files
- Add CSV export
- Add folder monitoring
- Add VirusTotal API integration

