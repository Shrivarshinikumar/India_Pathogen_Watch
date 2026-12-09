#!/bin/bash
set -e

echo "Step 1: searching NCBI"
python scripts/search_nipah.py

echo "Step 2: keeping complete genomes"
python scripts/filter_complete.py

echo "Step 3: dropping low-quality genomes"
python scripts/drop_messy.py

echo "Step 4: aligning with MAFFT"
mafft --auto --quiet data/nipah_india_clean.fasta > results/nipah_clean_aligned.fasta

echo "Step 5: building tree with FastTree"
FastTree -nt -gtr -quiet results/nipah_clean_aligned.fasta > results/nipah_tree.nwk

echo "Step 6: drawing the tree"
python scripts/plot_tree.py

echo "Step 7: listing mutations against FJ513078.1"
python scripts/mutations.py

echo "Step 8: summarising shared mutations"
python scripts/mutation_summary.py
