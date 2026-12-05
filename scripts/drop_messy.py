from Bio import SeqIO

drop = ["MN549407.1", "MN549410.1"]
keep = []

for record in SeqIO.parse("data/nipah_india_complete.fasta", "fasta"):
    if record.id not in drop:
        keep.append(record)

SeqIO.write(keep, "data/nipah_india_clean.fasta", "fasta")
print("Kept:", len(keep))
