import os
import re
import csv

SFM_DIR = "sfm_trc/"
OUTPUT_FILE = "triqui_trc_bible.csv"

def parse_sfm_file(filepath):
    book_code = os.path.basename(filepath).split("trc")[0].replace("/", "").replace("\\", "")
    if len(book_code) > 4:
        book_code = book_code[-3:]  # evita nombres extra largos

    entries = []
    current_chapter = None
    current_verse = None

    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            line = line.strip()

            # Capítulo
            if line.startswith(r"\c "):
                current_chapter = line.split(" ", 1)[1].strip()
                continue

            # Versículo
            if line.startswith(r"\v "):
                parts = line.split(" ", 2)
                if len(parts) >= 3:
                    current_verse = parts[1]
                    text = parts[2]
                    entries.append([book_code, current_chapter, current_verse, text])
                continue

    return entries


def process_all_sfm():
    all_entries = []

    for filename in os.listdir(SFM_DIR):
        if filename.lower().endswith(".sfm"):
            print("Procesando:", filename)
            filepath = os.path.join(SFM_DIR, filename)
            all_entries.extend(parse_sfm_file(filepath))

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["book", "chapter", "verse", "text_trc"])
        writer.writerows(all_entries)

    print("☺")


if __name__ == "__main__":
    process_all_sfm()
