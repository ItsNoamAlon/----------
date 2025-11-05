import os
from virus_scan import scan_file

def scan_directory(directory_path):
    for root, dirs, files in os.walk(directory_path):
        for file in files:
            file_path = os.path.join(root, file)

if __name__ == "__main__":
    directory_path = input("Enter the directory path to scan: ")
    scan_directory(directory_path)






