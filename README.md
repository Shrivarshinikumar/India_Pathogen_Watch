# India Pathogen Watch
Tracks Nipah virus genomes from India using public NCBI data, from download to phylogenetic tree, in one command.

## What it does
1. Searches NCBI for Nipah virus (Henipavirus nipahense) sequences from India
2. Keeps complete genomes (15,000 bp or longer)
3. Removes low-quality genomes with many uncertain bases
4. Aligns the genomes with MAFFT
5. Builds a phylogenetic tree with FastTree
6. Draws the tree and lists mutations against a reference genome

## How to run
```
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
sudo apt install mafft fasttree
./run_all.sh
```

## Results

### Data cleaning
- NCBI returned 73 sequences for Nipah virus and India
- 28 are complete genomes (over 15,000 bp), and 45 were short fragments that I removed
- 2 more genomes were dropped because they had too many uncertain bases, leaving 26

### Variation
- The alignment of the 26 genomes is 18,255 positions long
- 1,261 positions (about 6.9%) have at least two different bases
- Gaps and uncertain bases were ignored in this count

### Lineage split
- Mutations were counted against the reference genome FJ513078.1
- 112 positions separate the FJ513078.1 / PP554504.1 group from the other 24 genomes
- Every other genome carries at least 109 of these 112 positions

### Phylogenetic tree
![Phylogenetic tree of Indian Nipah genomes](results/nipah_tree.png)
