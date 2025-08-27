# Python File and Exception Handling Lab

## Author
Charles Omondi

---

## Overview
This repository contains Python programs designed to help you master file operations and exception handling. The exercises are practical, beginner-friendly, and demonstrate best practices for robust code. You will learn how to read and write files, modify file contents, and handle common errors gracefully.

---

## Contents

### 1. File Read & Write Challenge (`file_read_write.py`)
This program prompts the user for a file to read, modifies its contents (by converting all text to uppercase), and writes the result to a new file. It demonstrates:
- Reading files using Python's built-in functions
- Writing to files safely
- Modifying file contents
- Handling file-related errors (e.g., file not found, permission issues)

#### How to Use
1. Run the script: `python file_read_write.py`
2. Enter the name of the file you want to read.
3. Enter the name of the new file to write the modified contents.
4. The program will create the new file with the modified contents (all text in uppercase).

### 2. Error Handling Lab (`error_handling_lab.py`)
This program asks the user for a filename and attempts to read it. If the file does not exist or cannot be read, it displays a clear error message. It demonstrates:
- Using `try`/`except` blocks for error handling
- Catching specific exceptions (`FileNotFoundError`, `IOError`)
- Providing user-friendly feedback

#### How to Use
1. Run the script: `python error_handling_lab.py`
2. Enter the filename you wish to read.
3. If the file exists and is readable, its contents will be displayed. Otherwise, an error message will be shown.

---

## Learning Outcomes
- Understand how to perform file input/output in Python
- Learn to handle exceptions and errors gracefully
- Gain confidence in writing robust, user-friendly Python scripts
- Practice best practices for code readability and maintainability

---

## Additional Notes
- These scripts are designed for educational purposes and can be extended for more complex file operations.
- You can modify the file transformation logic in `file_read_write.py` to suit your needs (e.g., replace words, add lines, etc.).
- Exception handling is a critical skill for all Python developers. Experiment with different error scenarios to see how the programs respond.

---

## License
This project is for educational use by Charles Omondi. Feel free to use, modify, and share with proper attribution.

---

## Contact
For questions or feedback, reach out to Charles Omondi via GitHub 0721533429.
