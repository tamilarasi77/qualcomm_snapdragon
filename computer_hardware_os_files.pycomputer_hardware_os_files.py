
# Qualcomm Snapdragon AI Lab
# Week 1 - Computer Hardware, OS and File Basics

print("COMPUTER HARDWARE, OPERATING SYSTEM AND FILE BASICS")
print("-" * 55)

# Part 1: Computer Hardware
print("\n1. COMPUTER HARDWARE")

hardware = {
    "CPU": "Executes instructions and processes data.",
    "RAM": "Temporarily stores data currently in use.",
    "Storage": "Stores files and programs permanently.",
    "Keyboard": "An input device used to enter information.",
    "Monitor": "An output device that displays information."
}

for component, purpose in hardware.items():
    print(component, ":", purpose)

# Part 2: Operating System
print("\n2. OPERATING SYSTEM")

print("An operating system manages computer hardware and software.")
print("Examples: Windows, Linux and macOS.")
print("Main functions:")
print("- Memory management")
print("- File management")
print("- Process management")
print("- Device management")

# Part 3: File and Folder Basics
print("\n3. FILE AND FOLDER BASICS")

import os

folder_name = "sample_lab"
os.makedirs(folder_name, exist_ok=True)

file_path = os.path.join(folder_name, "sample_notes.txt")

with open(file_path, "w") as file:
    file.write("Qualcomm Snapdragon AI Lab\n")
    file.write("Learning computer hardware and file basics.\n")

with open(file_path, "r") as file:
    content = file.read()

print("Sample file created:", file_path)
print("\nFile contents:")
print(content)

print("File exists:", os.path.exists(file_path))

print("\nDay 3 exercise completed!")

