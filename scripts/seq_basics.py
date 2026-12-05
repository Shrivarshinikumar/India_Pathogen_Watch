from Bio.Seq import Seq

dna = Seq("ATGGCCATTGTAATGGGCCGCTGA")

print("Sequence:", dna)
print("Length:", len(dna))
print("Reverse complement:", dna.reverse_complement())
print("RNA:", dna.transcribe())
print("Protein:", dna.translate())
