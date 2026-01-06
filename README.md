# 📁 Automated File Organizer with Logging System

An automation tool built using **Python** that automatically organizes files into folders based on their file types and maintains a detailed **logging system** to track all operations performed.  
This project helps reduce manual effort and improves file management efficiency.

---

## 🚀 Project Overview
Managing cluttered directories manually is time-consuming and error-prone.  
This **Automated File Organizer** scans a target directory, categorizes files by extension, moves them into appropriate folders, and logs every action with timestamps for tracking and debugging purposes.

---

## ✨ Features
- Automatically organizes files by type (Documents, Images, Videos, etc.)
- Creates folders dynamically if they do not exist
- Maintains a log file with timestamps
- Handles exceptions gracefully
- Prevents overwriting existing files
- Lightweight and fast execution

---

## 🛠 Tech Stack
- **Python**
- **OS Module**
- **Shutil**
- **Logging Module**

---

## 📂 Project Structure

---

## ⚙️ How It Works
1. Scans all files in the target directory
2. Identifies file types based on extensions
3. Creates folders (if not already present)
4. Moves files to respective folders
5. Logs every operation with date and time

---

## ▶️ Usage
1. Place the script in the directory you want to organize  
2. Run the script using:
```bash
python organizer.py
2026-01-06 10:32:15 - INFO - Moved report.pdf to Documents folder

