import csv

import pdfplumber

PAGE = 21
PROVINCES = ["EC", "FS", "GP", "KZN", "LP", "MP", "NC", "NW", "WC", "RSA"]

with pdfplumber.open("data/report.pdf") as pdf:
    words = pdf.pages[PAGE - 1].extract_words()

records = []
for year in ["2022/2023", "2023/2024"]:
    # The year also appears in the paragraph above, so take the last match
    label = [w for w in words if w["text"] == year and w["x0"] < 150][-1]

    # Keep whole numbers on the same row as the label
    nums = [w for w in words
            if w["text"].isdigit() and -12 < w["top"] - label["top"] < 3]
    nums.sort(key=lambda w: w["x0"])  # left to right
    values = [int(w["text"]) for w in nums]

    assert len(values) == 10, "expected 9 provinces plus RSA"
    assert sum(values[:-1]) == values[-1], "provinces do not add up to RSA"

    for province, deaths in zip(PROVINCES[:-1], values[:-1]):
        records.append([year, province, deaths, PAGE])

with open("data/fatalities.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["period", "province", "fatalities", "pdf_page"])
    writer.writerows(records)

print(f"Saved {len(records)} rows to data/fatalities.csv")
