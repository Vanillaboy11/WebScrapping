import os
import zipfile
import requests
import csv
import re

ZIP_PATH = "C:\\Users\\User\\Desktop\\WebScrapping\\webscrapping\\eng-web_usfm.zip"
EXTRACT_DIR = "web_usfm"
OUTPUT_FILE = "english_web_bible.csv"

print("Extracting files...")
with zipfile.ZipFile(ZIP_PATH, "r") as zip_ref:
    zip_ref.extractall(EXTRACT_DIR)
print("✔ Files extracted to", EXTRACT_DIR)

# 3. Parse USFM files
def parse_usfm(filepath):
    entries = []
    current_book = os.path.basename(filepath).split("_")[0]
    current_chapter = None
    current_verse = None

    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            line = line.strip()

            # chapter
            if line.startswith(r"\c "):
                current_chapter = line.split(" ", 1)[1].strip()
                continue

            # verse
            if line.startswith(r"\v "):
                parts = line.split(" ", 2)
                if len(parts) >= 3:
                    current_verse = parts[1]
                    text = parts[2]
                    entries.append([current_book, current_chapter, current_verse, text])
                continue

    return entries


all_entries = []

for root, dirs, files in os.walk(EXTRACT_DIR):
    for filename in files:
        if filename.lower().endswith(".usfm") or filename.lower().endswith(".sfm"):
            path = os.path.join(root, filename)
            print("  →", filename)
            all_entries.extend(parse_usfm(path))

print("Saving final CSV:", OUTPUT_FILE)

with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["book", "chapter", "verse", "text_eng"])
    writer.writerows(all_entries)

print("☺")