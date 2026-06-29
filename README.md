# File Automation Project

## Overview
This project is a Python-based File Automation Script that performs common file management tasks automatically. It allows users to rename files, sort files into folders based on their extensions, and delete empty folders. The project also maintains a log of all operations and uses exception handling for reliable execution.

## Objectives
* Automate file management tasks.
* Rename files automatically.
* Sort files according to their extensions.
* Delete empty folders.
* Generate log files for performed operations.
* Accept user input for folder selection.

## Features
* Rename all files in a selected folder.
* Sort files into folders based on file extension.
* Remove empty folders.
* Generate logs using the `logging` module.
* Handle errors using exception handling.
* Interactive menu-driven program.

## Technologies Used
* Python 3
* OS Module
* datetime Module

## Project Structure
File_Automation_Project/
-automation.py
-README.md
-automation.log

 ## Requirements
* Python 3.x installed
* Visual Studio Code (recommended)
* Windows, macOS, or Linux

## How to Run the Project
1. Download or clone this repository.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

*  python automation.py *

5. Enter the folder path containing the files.
6. Choose one of the following options:


1. Rename Files
2. Sort Files
3. Clean Empty Folders

## Sample Input

Enter folder path:
D:\PROJECTS\Testfolder
Choose option (1-3):
2

## Sample Output
===== FILE AUTOMATION SYSTEM =====

Enter folder path:
D:\PROJECTS\Testfolder
1. Rename files
2. Sort files
3. Clean empty folders

Choose option (1-3): 2

Moved photo.jpg -> jpg
Moved notes.pdf -> pdf
Moved movie.mp4 -> mp4
Moved data.xlsx -> xlsx

Task completed successfully.

## Log File
All operations are automatically recorded in:
automation.log

2026-06-29 13:45:29,267 - INFO - Moved data.xlsx to xlsx
2026-06-29 13:45:29,280 - INFO - Moved movie.mp4 to mp4
2026-06-29 13:45:29,297 - INFO - Moved notes.pdf to pdf
2026-06-29 13:45:29,301 - INFO - Moved photo.jpg to jpg
2026-06-29 13:45:29,305 - INFO - Task completed
2026-06-29 13:50:23,930 - INFO - Task completed
2026-06-29 13:57:58,229 - INFO - Renamed data.xlsx to file_1.xlsx
2026-06-29 13:57:58,266 - INFO - Renamed movie.mp4 to file_2.mp4
2026-06-29 13:57:58,323 - INFO - Renamed notes.pdf to file_3.pdf
2026-06-29 13:57:58,356 - INFO - Renamed photo.jpg to file_4.jpg
2026-06-29 13:57:58,462 - INFO - Task completed
2026-06-29 13:58:57,900 - INFO - Task completed


## License
This project is created for educational and learning purposes.

CID:IS-2026-10579
    J SANJAYKUMAR
