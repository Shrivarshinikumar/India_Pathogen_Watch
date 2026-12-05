from Bio import SeqIO

complete = []

for record in SeqIO.parse("data/nipah_india.fasta", "fasta"):
    if len(record.seq) >= 15000:
        complete.append(record)

print("Complete genomes kept:", len(complete))

SeqIO.write(complete, "data/nipah_india_complete.fasta", "fasta")
print("Saved to data/nipah_india_complete.fasta")
