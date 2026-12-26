# File Integrity Checker

A small Python command-line tool that detects modified, added and deleted files using SHA-256 hashes.

## Requirements
Python 3.8 or newer. No external packages.

## Usage
```bash
python checker.py init my_folder    # save the current state
python checker.py check my_folder   # compare with the saved state
```

Example output:
```
[MODIFIED] notes.txt
[ADDED] unknown.exe
[DELETED] config.ini
```

Use `-b` to choose the baseline file, for example `-b my_folder.json`.
The exit code is 0 when nothing changed and 1 when changes are found.

## Run tests
```bash
python -m unittest
```

## Limitations
The baseline file is not protected. Store it somewhere an attacker cannot edit it.
