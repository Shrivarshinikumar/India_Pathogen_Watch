import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("results/nipah_stats.csv")

plt.hist(df["gc_percent"], bins=8, color="teal", edgecolor="black")
plt.xlabel("GC content (%)")
plt.ylabel("Number of genomes")
plt.title("GC content of Indian Nipah genomes (n=28)")
plt.savefig("results/gc_histogram.png", dpi=150)
print("Saved results/gc_histogram.png")
