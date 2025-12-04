import pandas as pd

TRC_CSV = "triqui_normalized.csv"
ENG_CSV = "english_normalized.csv"
OUT_CSV = "bible_trc_eng_merged.csv"

print("Cargando archivos...")
df_trc = pd.read_csv(TRC_CSV)
df_eng = pd.read_csv(ENG_CSV)

# Normalize if needed
df_trc["book"] = df_trc["book"].astype(str).str.strip()
df_eng["book"] = df_eng["book"].astype(str).str.strip()

df_trc["chapter"] = df_trc["chapter"].astype(str)
df_eng["chapter"] = df_eng["chapter"].astype(str)

df_trc["verse"] = df_trc["verse"].astype(str)
df_eng["verse"] = df_eng["verse"].astype(str)

print("Uniendo versículos...")
df_merged = pd.merge(
    df_trc,
    df_eng,
    on=["book", "chapter", "verse"],
    how="inner"   # inner = only matching verses
)

print("Versículos alineados:", len(df_merged))

df_merged.to_csv(OUT_CSV, index=False, encoding="utf-8")
print("✔ Archivo creado:", OUT_CSV)
