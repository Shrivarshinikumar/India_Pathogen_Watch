from Bio import Phylo
import matplotlib.pyplot as plt

tree = Phylo.read("results/nipah_tree.nwk", "newick")

tree.ladderize()
fig, ax = plt.subplots(figsize=(10, 8))
Phylo.draw(tree, axes=ax, do_show=False)
plt.title("Indian Nipah virus genomes (n=26)")
plt.savefig("results/nipah_tree.png", dpi=150, bbox_inches="tight")
print("Saved results/nipah_tree.png")
