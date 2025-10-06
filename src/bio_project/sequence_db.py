"""
Genomic Sequence Database Module
Handles SQLite database operations for genomic sequences and features
"""

import sqlite3
import pandas as pd
from pathlib import Path
from typing import List, Dict, Tuple, Optional

class GenomicDB:
    def __init__(self, db_path: str = "data/genomic_data.db"):
        """Initialize database connection and create tables
        
        Args:
            db_path: Path to SQLite database file
        """
        self.db_path = Path(db_path)
        self.init_database()
    
    def init_database(self) -> None:
        """Create database schema for genomic analysis"""
        conn = sqlite3.connect(str(self.db_path))
        cursor = conn.cursor()
        
        # Sequences table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS sequences (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sequence_id TEXT UNIQUE NOT NULL,
                sequence TEXT NOT NULL,
                length INTEGER,
                source_file TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Genomic features table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS genomic_features (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sequence_id TEXT,
                gc_content REAL,
                at_content REAL,
                sequence_length INTEGER,
                tp53_mutations INTEGER,
                brca1_mutations INTEGER,
                total_mutations INTEGER,
                kmer_diversity REAL,
                mutation_clustering REAL,
                complexity_score REAL,
                FOREIGN KEY (sequence_id) REFERENCES sequences (sequence_id)
            )
        """)
        
        # K-mer analysis table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS kmer_analysis (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sequence_id TEXT,
                kmer_size INTEGER,
                kmer_sequence TEXT,
                frequency INTEGER,
                FOREIGN KEY (sequence_id) REFERENCES sequences (sequence_id)
            )
        """)
        
        # Cancer stage predictions table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS stage_predictions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sequence_id TEXT,
                predicted_stage TEXT,
                confidence_score REAL,
                model_version TEXT,
                prediction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (sequence_id) REFERENCES sequences (sequence_id)
            )
        """)
        
        conn.commit()
        conn.close()
        print(f"Database initialized: {self.db_path}")
    
    def insert_sequence(self, sequence_id: str, sequence: str, source_file: str = "unknown") -> bool:
        """Insert a DNA sequence into the database
        
        Args:
            sequence_id: Unique identifier for the sequence
            sequence: DNA sequence string
            source_file: Source file name
            
        Returns:
            True if insertion successful, False otherwise
        """
        try:
            conn = sqlite3.connect(str(self.db_path))
            cursor = conn.cursor()
            
            cursor.execute("""
                INSERT OR REPLACE INTO sequences (sequence_id, sequence, length, source_file)
                VALUES (?, ?, ?, ?)
            """, (sequence_id, sequence, len(sequence), source_file))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error inserting sequence {sequence_id}: {e}")
            return False
    
    def insert_genomic_features(self, sequence_id: str, features: Dict) -> bool:
        """Insert genomic features for a sequence"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute("""
                INSERT OR REPLACE INTO genomic_features 
                (sequence_id, gc_content, at_content, sequence_length, tp53_mutations, 
                 brca1_mutations, total_mutations, kmer_diversity, mutation_clustering, complexity_score)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                sequence_id,
                features.get('gc_content', 0),
                features.get('at_content', 0),
                features.get('sequence_length', 0),
                features.get('tp53_mutations', 0),
                features.get('brca1_mutations', 0),
                features.get('total_mutations', 0),
                features.get('kmer_diversity', 0),
                features.get('mutation_clustering', 0),
                features.get('complexity_score', 0)
            ))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error inserting features for {sequence_id}: {e}")
            return False
    
    def insert_stage_prediction(self, sequence_id: str, stage: str, confidence: float, model: str = "KNN_v1") -> bool:
        """Insert cancer stage prediction"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute("""
                INSERT INTO stage_predictions (sequence_id, predicted_stage, confidence_score, model_version)
                VALUES (?, ?, ?, ?)
            """, (sequence_id, stage, confidence, model))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error inserting prediction for {sequence_id}: {e}")
            return False
    
    def get_all_sequences(self) -> pd.DataFrame:
        """Retrieve all sequences from database"""
        conn = sqlite3.connect(self.db_path)
        df = pd.read_sql_query("SELECT * FROM sequences", conn)
        conn.close()
        return df
    
    def get_genomic_features(self) -> pd.DataFrame:
        """Retrieve all genomic features"""
        conn = sqlite3.connect(self.db_path)
        df = pd.read_sql_query("SELECT * FROM genomic_features", conn)
        conn.close()
        return df
    
    def get_stage_predictions(self) -> pd.DataFrame:
        """Retrieve all stage predictions"""
        conn = sqlite3.connect(self.db_path)
        df = pd.read_sql_query("SELECT * FROM stage_predictions", conn)
        conn.close()
        return df
    
    def get_summary_stats(self) -> Dict:
        """Get database summary statistics"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Count records in each table
        stats = {}
        tables = ['sequences', 'genomic_features', 'stage_predictions']
        
        for table in tables:
            cursor.execute(f"SELECT COUNT(*) FROM {table}")
            stats[f"{table}_count"] = cursor.fetchone()[0]
        
        # Average sequence length
        cursor.execute("SELECT AVG(length) FROM sequences")
        stats['avg_sequence_length'] = cursor.fetchone()[0] or 0
        
        # Stage distribution
        cursor.execute("SELECT predicted_stage, COUNT(*) FROM stage_predictions GROUP BY predicted_stage")
        stage_dist = dict(cursor.fetchall())
        stats['stage_distribution'] = stage_dist
        
        conn.close()
        return stats
    
    def close(self):
        """Close database connection"""
        pass  # Using connection per operation pattern