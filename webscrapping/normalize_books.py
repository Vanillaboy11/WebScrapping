import pandas as pd
import re

TRC_CSV = "triqui_trc_bible.csv"
ENG_CSV = "english_web_bible_clean.csv"
OUT_TRC = "triqui_normalized.csv"
OUT_ENG = "english_normalized.csv"

print("loading files")
df_trc = pd.read_csv(TRC_CSV)
df_eng = pd.read_csv(ENG_CSV)

def extract_usfm_code(book_name):
    m = re.search(r"\d{2}-(\w{3})", book_name)
    if m:
        return m.group(1).upper()
    return book_name.upper().strip()

df_eng["book"] = df_eng["book"].apply(extract_usfm_code)

df_trc["book"] = df_trc["book"].str.upper().str.strip()

df_trc.to_csv(OUT_TRC, index=False, encoding="utf-8")
df_eng.to_csv(OUT_ENG, index=False, encoding="utf-8")

print("✔ Libros normalizados.")
print("→", OUT_TRC)
print("→", OUT_ENG)
