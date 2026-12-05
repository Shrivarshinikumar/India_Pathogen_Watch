from Bio import AlignIO

alignment = AlignIO.read("results/nipah_aligned.fasta", "fasta")
print("Sequences:", len(alignment))
print("Alignment length:", alignment.get_alignment_length())
