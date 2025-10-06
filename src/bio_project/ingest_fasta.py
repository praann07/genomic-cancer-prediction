"""
FASTA File Ingestion and Genomic Feature Extraction Module
Processes DNA sequences and computes biological features
"""

import pandas as pd
import numpy as np
from pathlib import Path
from typing import Dict, List, Tuple
from sequence_db import GenomicDB
import re

class GenomicAnalyzer:
    def __init__(self):
        """Initialize genomic analyzer with mutation patterns"""
        self.CANCER_MUTATIONS = {
            "TP53": ["CGG", "CAG", "GAA"],
            "BRCA1": ["TGA", "GTT", "GGA"],
            "ONCOGENES": ["ATC", "GCT", "TAA"],
            "TUMOR_SUPPRESSORS": ["CCG", "TTG", "AAC"]
        }
        
    def parse_fasta_file(self, file_path: str) -> List[Tuple[str, str]]:
        """Parse FASTA file and return list of (header, sequence) tuples"""
        sequences = []
        current_header = None
        current_sequence = []
        
        try:
            with open(file_path, 'r') as file:
                for line in file:
                    line = line.strip()
                    if line.startswith('>'):
                        if current_header:
                            sequences.append((current_header, ''.join(current_sequence)))
                        current_header = line[1:]  # Remove '>'
                        current_sequence = []
                    else:
                        current_sequence.append(line.upper())
                
                # Add last sequence
                if current_header:
                    sequences.append((current_header, ''.join(current_sequence)))
                    
        except FileNotFoundError:
            print(f"File not found: {file_path}")
            return []
        
        return sequences
    
    def detect_file_format(self, file_path: str) -> str:
        """Auto-detect file format based on content"""
        try:
            with open(file_path, 'r') as f:
                first_line = f.readline().strip()
                
            # Check if it starts with '>' (FASTA format)
            if first_line.startswith('>'):
                return 'fasta'
            
            # Check if it has tab-separated columns with headers
            try:
                df = pd.read_csv(file_path, sep='\t', nrows=1)
                if 'sequence' in df.columns:
                    return 'tsv'
            except:
                pass
            
            # Default to tsv for .txt files or fallback
            return 'tsv'
            
        except Exception as e:
            print(f"Error detecting file format: {e}")
            return 'unknown'

    def parse_tsv_file(self, file_path: str) -> List[Tuple[str, str]]:
        """Parse TSV file with sequence column"""
        try:
            df = pd.read_csv(file_path, sep='\t')
            if 'sequence' not in df.columns:
                print("Error: TSV file must have 'sequence' column")
                return []
            
            sequences = []
            for idx, row in df.iterrows():
                seq_id = f"seq_{idx+1}"
                sequence = str(row['sequence']).upper()
                sequences.append((seq_id, sequence))
            
            return sequences
        except Exception as e:
            print(f"Error parsing TSV file: {e}")
            return []
    
    def extract_genomic_features(self, sequence: str) -> Dict:
        """Extract comprehensive genomic features from DNA sequence
        
        Args:
            sequence: DNA sequence string
            
        Returns:
            Dictionary containing various genomic features
        """
        seq = sequence.upper().replace('N', '')  # Remove unknown bases
        length = len(seq)
        
        if length == 0:
            return self._empty_features()
        
        features = {}
        
        # Basic composition
        features['sequence_length'] = length
        features['gc_content'] = (seq.count('G') + seq.count('C')) / length * 100
        features['at_content'] = (seq.count('A') + seq.count('T')) / length * 100
        
        # Mutation analysis by gene type
        features['tp53_mutations'] = sum(seq.count(pattern) for pattern in self.CANCER_MUTATIONS['TP53'])
        features['brca1_mutations'] = sum(seq.count(pattern) for pattern in self.CANCER_MUTATIONS['BRCA1'])
        features['oncogene_mutations'] = sum(seq.count(pattern) for pattern in self.CANCER_MUTATIONS['ONCOGENES'])
        features['tumor_suppressor_mutations'] = sum(seq.count(pattern) for pattern in self.CANCER_MUTATIONS['TUMOR_SUPPRESSORS'])
        features['total_mutations'] = features['tp53_mutations'] + features['brca1_mutations'] + features['oncogene_mutations'] + features['tumor_suppressor_mutations']
        
        # Sequence complexity metrics
        features['kmer_diversity'] = self._calculate_kmer_diversity(seq, k=3)
        features['mutation_clustering'] = self._calculate_mutation_clustering(seq)
        features['complexity_score'] = self._calculate_complexity_score(seq)
        
        # Additional genomic metrics
        features['purine_content'] = (seq.count('A') + seq.count('G')) / length * 100
        features['pyrimidine_content'] = (seq.count('C') + seq.count('T')) / length * 100
        features['dinucleotide_cg'] = seq.count('CG') / (length - 1) * 100 if length > 1 else 0
        
        return features
    
    def _empty_features(self) -> Dict:
        """Return empty feature dictionary for invalid sequences"""
        return {
            'sequence_length': 0, 'gc_content': 0, 'at_content': 0,
            'tp53_mutations': 0, 'brca1_mutations': 0, 'oncogene_mutations': 0,
            'tumor_suppressor_mutations': 0, 'total_mutations': 0,
            'kmer_diversity': 0, 'mutation_clustering': 0, 'complexity_score': 0,
            'purine_content': 0, 'pyrimidine_content': 0, 'dinucleotide_cg': 0
        }
    
    def _calculate_kmer_diversity(self, sequence: str, k: int = 3) -> float:
        """Calculate k-mer diversity (Shannon entropy)"""
        if len(sequence) < k:
            return 0
        
        kmers = [sequence[i:i+k] for i in range(len(sequence) - k + 1)]
        kmer_counts = {}
        for kmer in kmers:
            kmer_counts[kmer] = kmer_counts.get(kmer, 0) + 1
        
        total_kmers = len(kmers)
        diversity = 0
        for count in kmer_counts.values():
            freq = count / total_kmers
            diversity -= freq * np.log2(freq)
        
        return diversity
    
    def _calculate_mutation_clustering(self, sequence: str) -> float:
        """Calculate mutation clustering score (standard deviation of distances)"""
        all_mutations = []
        for gene_patterns in self.CANCER_MUTATIONS.values():
            for pattern in gene_patterns:
                start = 0
                while True:
                    idx = sequence.find(pattern, start)
                    if idx == -1:
                        break
                    all_mutations.append(idx)
                    start = idx + 1
        
        if len(all_mutations) < 2:
            return 0
        
        all_mutations.sort()
        distances = [all_mutations[i+1] - all_mutations[i] for i in range(len(all_mutations)-1)]
        return np.std(distances) if distances else 0
    
    def _calculate_complexity_score(self, sequence: str) -> float:
        """Calculate sequence complexity based on multiple metrics"""
        if len(sequence) == 0:
            return 0
        
        # Low complexity regions (repeats)
        repeat_score = 1 - (len(set(sequence)) / len(sequence))
        
        # Entropy
        base_freqs = [sequence.count(base) / len(sequence) for base in 'ATCG']
        entropy = -sum(freq * np.log2(freq) for freq in base_freqs if freq > 0)
        
        # Combine scores
        complexity = (entropy / 2) + (1 - repeat_score)  # Normalized to 0-2 range
        return complexity
    
    def create_independent_stage(self, features: Dict) -> str:
        """Create cancer stage based on multiple independent factors"""
        # Multi-factor scoring system
        mutation_score = (
            features['tp53_mutations'] * 2.0 +
            features['brca1_mutations'] * 1.5 +
            features['oncogene_mutations'] * 1.2 +
            features['tumor_suppressor_mutations'] * 1.8
        ) / 20
        
        complexity_score = features['kmer_diversity'] / 4  # Normalize diversity
        gc_bias_score = abs(features['gc_content'] - 50) / 25  # Deviation from 50%
        clustering_score = features['mutation_clustering'] / 200  # Normalize clustering
        length_factor = min(features['sequence_length'] / 1000, 2)  # Length factor
        
        total_score = mutation_score + complexity_score + gc_bias_score + clustering_score + length_factor
        
        # Stage thresholds
        if total_score >= 4.0:
            return "Advanced"
        elif total_score >= 2.5:
            return "Intermediate"
        elif total_score >= 1.2:
            return "Early"
        else:
            return "Healthy"


def ingest_sequences_to_db(file_path: str, db_path: str = "genomic_data.db"):
    """Main function to ingest sequences and compute features"""
    print(f"Starting ingestion of {file_path}")
    
    # Initialize components
    db = GenomicDB(db_path)
    analyzer = GenomicAnalyzer()
    
    # Auto-detect file format
    detected_format = analyzer.detect_file_format(file_path)
    print(f"Detected file format: {detected_format}")
    
    # Parse input file based on detected format
    if detected_format == 'fasta':
        sequences = analyzer.parse_fasta_file(file_path)
    elif detected_format == 'tsv':
        sequences = analyzer.parse_tsv_file(file_path)
    else:
        print("Unsupported file format. File must be FASTA or TSV format")
        return
    
    if not sequences:
        print("No sequences found in file")
        return
    
    print(f"Found {len(sequences)} sequences")
    
    # Process each sequence
    processed = 0
    for seq_id, sequence in sequences:
        # Clean sequence ID
        clean_id = re.sub(r'[^\w\-_]', '_', seq_id)[:50]  # Clean and truncate
        
        # Insert sequence
        if db.insert_sequence(clean_id, sequence, file_path):
            # Extract and insert features
            features = analyzer.extract_genomic_features(sequence)
            if db.insert_genomic_features(clean_id, features):
                # Generate stage prediction
                stage = analyzer.create_independent_stage(features)
                confidence = np.random.uniform(0.7, 0.95)  # Simulate confidence
                db.insert_stage_prediction(clean_id, stage, confidence)
                processed += 1
        
        if processed % 100 == 0:
            print(f"Processed {processed} sequences...")
    
    print(f"Successfully processed {processed} sequences")
    print(f"Database updated: {db_path}")
    
    # Print summary
    stats = db.get_summary_stats()
    print("\n=== DATABASE SUMMARY ===")
    for key, value in stats.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    # Example usage
    import sys
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
        ingest_sequences_to_db(file_path)
    else:
        print("Usage: python ingest_fasta.py <file_path>")
        print("Example: python ingest_fasta.py chimpanzee.txt")