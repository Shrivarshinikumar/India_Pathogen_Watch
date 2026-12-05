from Bio import Entrez
Entrez.email ="shrivarshini.kumar916@gmail.com"
search_term = 'Henipavirus nipahense[Organism] AND India'

handle = Entrez.esearch(db="nucleotide", term=search_term, retmax=100)
results = Entrez.read(handle)
handle.close()


print("Total matches:", results["Count"])
print("IDs returned:", len(results["IdList"]))
print(results["IdList"][:5])

id_list = results["IdList"]
handle = Entrez.efetch(db="nucleotide", id=id_list, rettype="fasta", retmode="text")
fasta_data = handle.read()
handle.close()

with open("data/nipah_india.fasta", "w") as f:
    f.write(fasta_data)
print("Saved to data/nipah_india.fasta")
