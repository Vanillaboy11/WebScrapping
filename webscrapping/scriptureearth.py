import requests
import csv
import re

# URL del archivo SFM de los Salmos (Triqui de Copala)
URL = "https://scriptureearth.org/data/trc/viewer/19PSAtrc.SFM"

sfm_text = requests.get(URL).text

output = []
libro = "Salmos"   # PSA = Psalms

capitulo_actual = None

for line in sfm_text.splitlines():

    # Capítulo: \c NUMERO
    if line.startswith("\\c "):
        capitulo_actual = int(line.replace("\\c ", "").strip())
    
    # Versículo: \v NUMERO TEXTO
    elif line.startswith("\\v "):
        # separa número y texto
        match = re.match(r"\\v (\d+)\s+(.*)", line)
        if match:
            versiculo = int(match.group(1))
            texto = match.group(2).strip()

            output.append([libro, capitulo_actual, versiculo, texto])


# Guardar CSV
with open("triqui_copala_psalms.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["libro", "capitulo", "versiculo", "texto_triqui_copala"])
    writer.writerows(output)

print("☺")
