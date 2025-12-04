import requests
import csv
import re

# SFM Psalms file (Triqui de Copala)
URL = "https://scriptureearth.org/data/trc/viewer/19PSAtrc.SFM"

sfm_text = requests.get(URL).text

output = []
book = "Psalms"   # PSA = Psalms

current_chapter = None

for line in sfm_text.splitlines():

    # Chapter: \c NUMBER
    if line.startswith("\\c "):
        capitulo_actual = int(line.replace("\\c ", "").strip())
    
    # Verse: \v NUMBER TEXT
    elif line.startswith("\\v "):
        # separate number and text
        match = re.match(r"\\v (\d+)\s+(.*)", line)
        if match:
            versiculo = int(match.group(1))
            texto = match.group(2).strip()

            output.append([book, current_chapter, versiculo, texto])


with open("triqui_copala_psalms.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["book", "chapter", "verse", "text_triqui_copala"])
    writer.writerows(output)

print("☺")
