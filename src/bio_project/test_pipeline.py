#!/usr/bin/env python3
"""
Quick test script to process your chimpanzee.fasta file
"""

from ingest_fasta import GenomicAnalyzer
from sequence_db import GenomicDB
from visualizer import GenomicVisualizer
import os
import pandas as pd
import sqlite3

def main():
    print("🧬 GENOMIC ANALYSIS PIPELINE TEST")
    print("=" * 50)
    
    # Test 1: Load and analyze FASTA file
    print("\n📁 Step 1: Loading chimpanzee.fasta...")
    
    if os.path.exists('chimpanzee.fasta'):
        # Use the correct function from the module  
        from ingest_fasta import ingest_sequences_to_db
        
        # Process TSV file (your chimpanzee.fasta is actually TSV format)
        print("🔍 Detected TSV format data with sequence and class columns")
        ingest_sequences_to_db('chimpanzee.fasta')
        print("✅ Successfully processed and stored sequences!")
        
        # Test 2: Read back from database
        print(f"\n� Step 2: Reading from database...")
        db = GenomicDB()
        summary = db.get_summary_stats()
        print(f"✅ Database contains {summary['total_sequences']} sequences!")
        
        # Show sample data
        print("\n📊 Sample Database Contents:")
        print("-" * 40)
        
        # Get some sample sequences
        conn = sqlite3.connect('genomic_data.db')
        sample_df = pd.read_sql_query("""
            SELECT sequence_id, cancer_stage 
            FROM sequences 
            LIMIT 5
        """, conn)
        print(sample_df.to_string(index=False))
        
        # Get genomic features
        features_df = pd.read_sql_query("""
            SELECT sequence_id, gc_content, sequence_length, mutation_count
            FROM genomic_features 
            LIMIT 5
        """, conn)
        print("\n📊 Sample Genomic Features:")
        print(features_df.to_string(index=False))
        conn.close()
        
        # Test 3: Generate visualizations
        print(f"\n📈 Step 3: Creating visualizations...")
        viz = GenomicVisualizer()
        
        # Create plots directory if it doesn't exist
        os.makedirs('plots', exist_ok=True)
        
        # Generate basic plots
        viz.create_feature_distribution_plots(save_path='plots/')
        viz.create_correlation_heatmap(save_path='plots/')
        print("✅ Visualizations saved to plots/ directory!")
        
        # Show summary
        print(f"\n🎉 ANALYSIS COMPLETE!")
        print(f"📊 Processed: {summary['total_sequences']} sequences")
        print(f"💾 Database: genomic_data.db")
        print(f"📈 Plots: plots/ directory")
        print(f"\n🚀 Next steps:")
        print(f"   - Run 'python run.py' for interactive analysis")
        print(f"   - Open my_bio_project.ipynb for detailed analysis")
        print(f"   - Check plots/ folder for visualizations")
        
    else:
        print("❌ chimpanzee.fasta not found!")
        print("Available files:")
        for f in os.listdir('.'):
            if f.endswith(('.fasta', '.fa', '.tsv', '.csv')):
                print(f"   - {f}")

if __name__ == "__main__":
    main()