import pandas as pd
import matplotlib.pyplot as plt
import re
from collections import Counter

# 1. Load dataset
df = pd.read_csv("C:\\Users\\User\\Desktop\\WebScrapping\\datasets\\final final\\bible_trc_eng_merged.csv")

# 2. Cleaning functions
def clean_text(txt):
    if pd.isna(txt):
        return ""
    txt = txt.lower()
    txt = re.sub(r"[^\w\sáéíóúü̱ꞌ̱]", "", txt)  # keep letters, numbers, accents
    txt = re.sub(r"\s+", " ", txt).strip()
    return txt

df["clean_trc"] = df["text_trc"].apply(clean_text)
df["clean_eng"] = df["text_eng"].apply(clean_text)

# tokenize
df["tokens_trc"] = df["clean_trc"].apply(lambda x: x.split())
df["tokens_eng"] = df["clean_eng"].apply(lambda x: x.split())

df["len_trc"] = df["tokens_trc"].apply(len)
df["len_eng"] = df["tokens_eng"].apply(len)

# 3. General metrics
print("===== General Metrics =====")
print("Total verses:", len(df))
print("\nAverage length TRC:", df["len_trc"].mean())
print("Average length ENG:", df["len_eng"].mean())

print("\nVoc. TRC:", len(set(" ".join(df.clean_trc).split())))
print("Voc. ENG:", len(set(" ".join(df.clean_eng).split())))

# 4. Histograms
plt.figure(figsize=(10,5))
plt.hist(df["len_trc"], bins=40, alpha=0.6, label="TRC")
plt.hist(df["len_eng"], bins=40, alpha=0.6, label="ENG")
plt.title("Distribution of lengths per verse")
plt.xlabel("Words per verse")
plt.ylabel("Frequency")
plt.legend()
plt.show()

# 5. Most frequent words
def show_top_words(tokens, language):
    all_words = []
    for lst in tokens:
        all_words.extend(lst)
    freq = Counter(all_words)
    top20 = freq.most_common(20)
    print(f"\n===== Top 20 most frequent words ({language}) =====")
    for w,f in top20:
        print(f"{w}: {f}")

show_top_words(df.tokens_trc, "TRC")
show_top_words(df.tokens_eng, "ENG")

# 6. Comparison by chapter
chapter_stats = df.groupby(["book","chapter"])[["len_trc","len_eng"]].mean()
print("\n===== Average length by chapter =====")
print(chapter_stats.head())

chapter_stats.plot(figsize=(10,5))
plt.title("Chapter-by-chapter comparison")
plt.ylabel("Average length (words)")
plt.show()

# 7. Ratio TRC/ENG
df_valid = df[df["len_eng"] > 0].copy()
df_valid["ratio"] = df_valid["len_trc"] / df_valid["len_eng"]
print("\nAverage TRC/ENG:", df_valid["ratio"].mean())
print(f"Verses excluded (len_eng=0): {len(df) - len(df_valid)}")

plt.figure(figsize=(10,4))
plt.hist(df_valid["ratio"], bins=40, color="gray")
plt.title("Distribution of TRC / ENG length ratio")
plt.xlabel("Ratio")
plt.ylabel("Frequency")
plt.show()
