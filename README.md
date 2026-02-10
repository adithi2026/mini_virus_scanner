# Mini Virus Scanner GUI

A simple Python-based desktop application that scans folders for suspicious files using hash comparison. This project demonstrates the basic concept behind antivirus scanners and provides a beginner-friendly graphical interface using Tkinter.

## Features

* Folder selection using a file browser
* Recursive file scanning
* MD5 hash-based virus detection
* Scrollable results display
* Simple and lightweight GUI
* Educational demonstration of antivirus principles

## How It Works

The scanner generates an MD5 hash (digital fingerprint) for each file in a selected folder. It compares these hashes with a small demo virus database. If a match is found, the file is flagged as suspicious.

Note: This project is for learning purposes only and is not a replacement for professional antivirus software.

## Requirements

* Python 3.x
* Tkinter (usually included with Python)

## Installation

1. Install Python from the official website if not already installed.
2. Download or clone this project.
3. Save the script as:

```
virus_scanner_gui.py
```

## How to Run

Open a terminal or command prompt in the project folder and run:

```
python virus_scanner_gui.py
```

The application window will open.

## Usage

1. Click **Browse** to select a folder.
2. Click **Start Scan** to begin scanning.
3. View results in the output window:

   * `[SAFE]` indicates no match found
   * `[ALERT]` indicates a suspicious file detected

## Project Structure

```
virus_scanner_gui.py   # Main GUI scanner application
README.md              # Project documentation
```

## Limitations

* Uses a small demo virus database
* Cannot detect modern or unknown malware
* No real-time protection
* Intended only as an learning project

## Future Improvements

* Real-time file monitoring
* Quarantine or delete infected files
* Progress bar during scanning
* Colored result highlighting
* Machine learning-based detection
* Packaging as a desktop executable

## Disclaimer

This tool is created for educational purposes only. For real system protection, use trusted professional antivirus software.

## License

Free to use for educational and personal projects.
