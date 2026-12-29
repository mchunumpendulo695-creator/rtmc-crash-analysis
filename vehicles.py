import pdfplumber

# Row order as printed in Table 4
CODES = ["GP", "KZN", "WC", "EC", "FS", "MP", "NW", "LP", "NC", "RSA"]

with pdfplumber.open("data/report.pdf") as pdf:
    words = pdf.pages[30].extract_words()  # page 31

# Digits inside the Dec-23 column (x) and the table rows (top)
digits = [w for w in words
          if w["text"].isdigit() and 195 < w["x0"] < 252 and 315 < w["top"] < 575]

rows = {}
for w in digits:
    rows.setdefault(round(w["top"]), []).append(w)

numbers = []
for top in sorted(rows):
    parts = sorted(rows[top], key=lambda w: w["x0"])
    numbers.append(int("".join(w["text"] for w in parts)))

assert len(numbers) == len(CODES), "expected 10 rows"
vehicles = dict(zip(CODES, numbers))
total = vehicles.pop("RSA")
assert sum(vehicles.values()) == total, "provinces do not add up to RSA"

if __name__ == "__main__":
    print(vehicles, total)
