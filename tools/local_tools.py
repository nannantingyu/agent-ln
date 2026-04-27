import os

def list_files(path="."):
    return {
        "files": os.listdir(path),
        "base_path": path
    }

def read_file(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def search_text(path, keyword):
    text = read_file(path)
    return [line for line in text.split("\n") if keyword in line]