from Bio import AlignIO
import pandas as pd

alignment = AlignIO.read("results/nipah_clean_aligned.fasta", "fasta")

for record in alignment:
    if record.id == "FJ513078.1":
        reference = record

print("Reference:", reference.id, len(reference.seq))
rows = []
for record in alignment:
    if record.id == reference.id:
        continue
    count = 0
    for i in range(len(reference.seq)):
        ref_base = reference.seq[i].upper()
        base = record.seq[i].upper()
        if ref_base in "ACGT" and base in "ACGT" and ref_base != base:
            count += 1
            rows.append({"genome": record.id, "position": i + 1, "ref": ref_base, "alt": base})
    print(record.id, count)
df = pd.DataFrame(rows)
df.to_csv("results/mutations.csv", index=False)
print("Mutation rows saved:", len(df))
