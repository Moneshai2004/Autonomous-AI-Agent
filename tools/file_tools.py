import os
import subprocess

DOWNLOADS_PATH = os.path.expanduser("~/Downloads")

def open_downloads():
    subprocess.Popen(['xdg-open', DOWNLOADS_PATH])

def open_file(filename: str):
    print(f"Searching for: '{filename}'")
    filename = filename.lower()
    matches = []

    for root, dirs, files in os.walk(DOWNLOADS_PATH):
        for file in files:
            print(f"Checking: {file}")
            if filename in file.lower():
                matches.append(os.path.join(root, file))

    if len(matches) == 1:
        subprocess.Popen(["xdg-open", matches[0]])
        print(f"Opened: {os.path.basename(matches[0])}")

    elif len(matches) > 1:
        print("Multiple files found:")
        for i, file in enumerate(matches):
            print(f"{i+1}. {os.path.basename(file)}")

        choice = input("Enter file number: ")
        if choice.isdigit():
            index = int(choice) - 1
            if 0 <= index < len(matches):
                subprocess.Popen(["xdg-open", matches[index]])

    else:
        print("File not found")