from Bio import Entrez, SeqIO

Entrez.email = "shrivarshini.kumar916@gmail.com"
handle = Entrez.efetch(db="nucleotide", id="FJ513078", rettype="fasta", retmode="text")
record = SeqIO.read(handle, "fasta")
handle.close()

print(record.id)
print(record.description)
print(len(record.seq))

from Bio.SeqUtils import gc_fraction
print("GC content:", gc_fraction(record.seq)*100)
