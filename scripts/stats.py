from Bio import SeqIO
from Bio.SeqUtils import gc_fraction
import pandas as pd

rows = []

for record in SeqIO.parse("data/nipah_india_complete.fasta", "fasta"):
    rows.append({
        "accession": record.id,
        "length": len(record.seq),
        "gc_percent": round(gc_fraction(record.seq) * 100, 2)
    })

df = pd.DataFrame(rows)
print(df)
print(df.describe())
df.to_csv("results/nipah_stats.csv", index=False)
