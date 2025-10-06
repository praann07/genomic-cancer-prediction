#!/usr/bin/env python3
"""
Test to identify the format of chimpanzee.fasta file
"""

import pandas as pd

def test_file_format():
    print("🔍 Checking chimpanzee.fasta format...")
    
    try:
        # Try TSV format
        df = pd.read_csv('chimpanzee.fasta', sep='\t')
        print(f"✅ TSV format detected: {len(df)} rows")
        print(f"📊 Columns: {list(df.columns)}")
        print("\n📋 First few rows:")
        print(df.head(3).to_string(index=False))
        return "TSV"
    except Exception as e:
        print(f"❌ TSV parsing failed: {e}")
        
        # Try FASTA format
        print("\n🧬 Checking FASTA format...")
        try:
            with open('chimpanzee.fasta', 'r') as f:
                lines = f.readlines()[:5]
                print("First 5 lines:")
                for i, line in enumerate(lines):
                    print(f"{i+1}: {line.strip()[:60]}...")
                return "FASTA"
        except Exception as e2:
            print(f"❌ FASTA check failed: {e2}")
            return "UNKNOWN"

if __name__ == "__main__":
    test_file_format()