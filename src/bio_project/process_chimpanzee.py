#!/usr/bin/env python3
"""
Direct test to process chimpanzee data properly
"""

from sequence_db import GenomicDB
from ingest_fasta import GenomicAnalyzer
from visualizer import GenomicVisualizer
import pandas as pd
import os

def process_chimpanzee_data():
    print("🧬 PROCESSING CHIMPANZEE GENOMIC DATA")
    print("=" * 50)
    
    # Step 1: Load TSV data directly
    print("\n📁 Step 1: Loading TSV data...")
    df = pd.read_csv('chimpanzee.fasta', sep='\t')
    print(f"✅ Loaded {len(df)} sequences with classes: {sorted(df['class'].unique())}")
    
    # Step 2: Initialize analyzer and database
    print("\n💾 Step 2: Processing sequences...")
    analyzer = GenomicAnalyzer()
    db = GenomicDB()
    
    processed = 0
    for idx, row in df.iterrows():
        seq_id = f"chimp_seq_{idx+1}"
        sequence = str(row['sequence']).upper()
        cancer_stage_map = {0: "Healthy", 1: "Healthy", 2: "Early", 3: "Early", 4: "Intermediate", 5: "Advanced", 6: "Advanced"}
        cancer_stage = cancer_stage_map.get(int(row['class']), "Unknown")
        
        # Extract features
        features = analyzer.extract_genomic_features(sequence)
        
        # Store in database
        db.insert_sequence(sequence_id=seq_id, sequence=sequence, source_file="chimpanzee.fasta")
        
        # Store features (pass the whole features dictionary)
        db.insert_genomic_features(sequence_id=seq_id, features=features)
        
        processed += 1
        if processed % 100 == 0:
            print(f"   Processed {processed}/{len(df)} sequences...")
    
    print(f"✅ Successfully processed {processed} sequences!")
    
    # Step 3: Generate summary
    print(f"\n📊 Step 3: Database Summary...")
    summary = db.get_summary_stats()
    print(f"   Total sequences: {summary['total_sequences']}")
    print(f"   Cancer stages: {summary['stage_distribution']}")
    
    # Step 4: Create visualizations
    print(f"\n📈 Step 4: Creating visualizations...")
    os.makedirs('plots', exist_ok=True)
    
    viz = GenomicVisualizer()
    viz.create_feature_distribution_plots(save_path='plots/')
    viz.create_correlation_heatmap(save_path='plots/')
    print("✅ Visualizations saved to plots/ directory!")
    
    print(f"\n🎉 ANALYSIS COMPLETE!")
    print(f"📊 Your chimpanzee dataset: {len(df)} sequences")
    print(f"💾 Database: genomic_data.db")
    print(f"📈 Plots: plots/ directory")
    print(f"\n🚀 What you can do next:")
    print(f"   1. Run 'python run.py' for interactive analysis")
    print(f"   2. Open my_bio_project.ipynb for detailed analysis")
    print(f"   3. Check plots/ folder for your genomic visualizations")

if __name__ == "__main__":
    process_chimpanzee_data()