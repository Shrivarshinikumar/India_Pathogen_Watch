from Bio import SeqIO
for record in SeqIO.parse("data/nipah_india.fasta", "fasta"):
	print(record.id,len(record.seq))
