# 🧬 Genomic Cancer Prediction API Reference

This document provides detailed API documentation for all modules in the Genomic Cancer Prediction project.

## Table of Contents
- [GenomicDB](#genomicdb)
- [GenomicAnalyzer](#genomicanalyzer)
- [GenomicVisualizer](#genomicvisualizer)
- [GenomicCLI](#genomiccli)

## GenomicDB

SQLite database interface for storing and retrieving genomic data.

### Constructor
```python
GenomicDB(db_path: str = "genomic_data.db")
```

### Methods

#### `insert_sequence(sequence_id: str, sequence: str, source_file: str = "unknown") -> bool`
Inserts a DNA sequence into the database.

**Parameters:**
- `sequence_id`: Unique identifier for the sequence
- `sequence`: DNA sequence string
- `source_file`: Source file name (default: "unknown")

**Returns:** `True` if successful, `False` otherwise

#### `insert_genomic_features(sequence_id: str, features: Dict) -> bool`
Inserts computed genomic features for a sequence.

**Parameters:**
- `sequence_id`: Sequence identifier
- `features`: Dictionary of genomic features

**Returns:** `True` if successful, `False` otherwise

#### `insert_stage_prediction(sequence_id: str, stage: str, confidence: float, model: str = "KNN_v1") -> bool`
Inserts cancer stage prediction results.

**Parameters:**
- `sequence_id`: Sequence identifier
- `stage`: Predicted cancer stage
- `confidence`: Prediction confidence score
- `model`: Model version identifier

**Returns:** `True` if successful, `False` otherwise

#### `get_all_sequences() -> pd.DataFrame`
Retrieves all sequences from the database.

**Returns:** DataFrame containing sequence data

#### `get_genomic_features() -> pd.DataFrame`
Retrieves all genomic features.

**Returns:** DataFrame containing feature data

#### `get_stage_predictions() -> pd.DataFrame`
Retrieves all stage predictions.

**Returns:** DataFrame containing prediction data

#### `get_summary_stats() -> Dict`
Returns database summary statistics.

**Returns:** Dictionary with counts and statistics

## GenomicAnalyzer

Handles file parsing and genomic feature extraction.

### Constructor
```python
GenomicAnalyzer()
```

### Methods

#### `parse_fasta_file(file_path: str) -> List[Tuple[str, str]]`
Parses FASTA format files.

**Parameters:**
- `file_path`: Path to FASTA file

**Returns:** List of (header, sequence) tuples

#### `parse_tsv_file(file_path: str) -> List[Tuple[str, str]]`
Parses TSV files with sequence data.

**Parameters:**
- `file_path`: Path to TSV file

**Returns:** List of (sequence_id, sequence) tuples

#### `detect_file_format(file_path: str) -> str`
Auto-detects file format.

**Parameters:**
- `file_path`: Path to file

**Returns:** Format string ('fasta', 'tsv', or 'unknown')

#### `extract_genomic_features(sequence: str) -> Dict`
Extracts comprehensive genomic features from DNA sequence.

**Parameters:**
- `sequence`: DNA sequence string

**Returns:** Dictionary of computed features including:
- `sequence_length`: Length of sequence
- `gc_content`: GC content percentage
- `at_content`: AT content percentage
- `tp53_mutations`: TP53 mutation count
- `brca1_mutations`: BRCA1 mutation count
- `total_mutations`: Total mutation count
- `kmer_diversity`: K-mer diversity score
- `mutation_clustering`: Mutation clustering score
- `complexity_score`: Sequence complexity score

## GenomicVisualizer

Creates publication-quality visualizations for genomic data.

### Constructor
```python
GenomicVisualizer(db_path: str = "genomic_data.db")
```

### Methods

#### `create_feature_distribution_plots(save_path: str = "plots/")`
Creates comprehensive feature distribution plots.

**Parameters:**
- `save_path`: Directory to save plots (default: "plots/")

#### `create_correlation_heatmap(save_path: str = "plots/")`
Generates correlation heatmap of genomic features.

**Parameters:**
- `save_path`: Directory to save plots (default: "plots/")

#### `create_stage_prediction_analysis(save_path: str = "plots/")`
Creates stage prediction analysis plots.

**Parameters:**
- `save_path`: Directory to save plots (default: "plots/")

#### `create_interactive_3d_plot(save_path: str = "plots/")`
Generates interactive 3D visualization.

**Parameters:**
- `save_path`: Directory to save plots (default: "plots/")

#### `create_genomic_summary_dashboard(save_path: str = "plots/")`
Creates comprehensive summary dashboard.

**Parameters:**
- `save_path`: Directory to save plots (default: "plots/")

## GenomicCLI

Command-line interface for the genomic analysis pipeline.

### Constructor
```python
GenomicCLI()
```

### Methods

#### `run()`
Starts the interactive CLI interface.

#### `ingest_file(file_path: str)`
Ingests data from file into database.

**Parameters:**
- `file_path`: Path to input file

#### `view_database_summary()`
Displays database statistics.

#### `export_data()`
Exports data to CSV files.

#### `run_feature_analysis()`
Runs genomic feature extraction.

#### `generate_predictions()`
Generates cancer stage predictions.

#### `create_visualizations()`
Creates all visualization plots.

## Data Structures

### Genomic Features Dictionary
```python
{
    'sequence_length': int,
    'gc_content': float,        # Percentage
    'at_content': float,        # Percentage
    'tp53_mutations': int,
    'brca1_mutations': int,
    'total_mutations': int,
    'kmer_diversity': float,    # Shannon entropy
    'mutation_clustering': float,
    'complexity_score': float
}
```

### Cancer Stages
- `'Healthy'`: No cancer indicators
- `'Early'`: Early stage cancer
- `'Intermediate'`: Intermediate progression
- `'Advanced'`: Advanced stage cancer

## Error Handling

All methods include comprehensive error handling with informative error messages. Database operations use try-except blocks, and file operations check for file existence before processing.

## Dependencies

- `sqlite3`: Database operations
- `pandas`: Data manipulation
- `numpy`: Numerical computations
- `matplotlib`: Static plotting
- `seaborn`: Statistical visualizations
- `plotly`: Interactive visualizations
- `biopython`: Bioinformatics utilities