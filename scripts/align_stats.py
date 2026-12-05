from Bio import AlignIO

alignment = AlignIO.read("results/nipah_clean_aligned.fasta", "fasta")
print("Sequences:", len(alignment))
print("Alignment length:", alignment.get_alignment_length())

variable = 0

for i in range(alignment.get_alignment_length()):
    column = set(alignment[:, i].upper())
    column = column & set("ACGT")
    if len(column) > 1:
        variable += 1

print("Variable positions:", variable)

ambiguous = 0
for record in alignment:
    ambiguous += sum(1 for base in str(record.seq).upper() if base not in "ACGT-")
print("Ambiguous letters:", ambiguous)

for record in alignment:
    count = sum(1 for base in str(record.seq).upper() if base not in "ACGT-")
    print(record.id, count)
