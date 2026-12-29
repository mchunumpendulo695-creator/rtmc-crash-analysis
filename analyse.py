import pandas as pd

from vehicles import vehicles  # read from page 31 of the report

df = pd.read_csv("data/fatalities.csv")
df = df[df["period"] == "2023/2024"].copy()

df["vehicles"] = df["province"].map(vehicles)
assert df["vehicles"].notna().all(), "a province has no vehicle figure"

df["rate"] = df["fatalities"] / df["vehicles"] * 100000

result = df[["province", "fatalities", "vehicles", "rate"]]
print(result.sort_values("rate", ascending=False).round(1).to_string(index=False))
