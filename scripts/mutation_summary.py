import pandas as pd

df = pd.read_csv("results/mutations.csv")
counts = df.groupby("position").size().sort_values(ascending=False)
print(counts.head(10))
print("Positions changed in 20 or more genomes:", (counts >= 20).sum())


print("Exactly 25 genomes:", (counts == 25).sum())
print("Exactly 24 genomes:", (counts == 24).sum())

pos24 = counts[counts == 24].index
subset = df[df["position"].isin(pos24)]
print("PP554504.1 carries:", (subset["genome"] == "PP554504.1").sum(), "of", len(pos24))
print("Other genomes carry (lowest):", subset["genome"].value_counts().min())
