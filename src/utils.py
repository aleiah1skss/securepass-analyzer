import json
import os

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def load_common_passwords():
    path = os.path.join(BASE_DIR, "data", "common_passwords.txt")
    if not os.path.exists(path):
        return []

    with open(path, "r", encoding="utf-8") as f:
        return [line.strip().lower() for line in f if line.strip()]

def load_patterns():
    path = os.path.join(BASE_DIR, "data", "patterns.json")
    if not os.path.exists(path):
        return []

    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)
