# 📖 Genomic Cancer Prediction Usage Guide

This guide provides step-by-step instructions for using the Genomic Cancer Prediction pipeline.

## Table of Contents
- [Quick Start](#quick-start)
- [Data Preparation](#data-preparation)
- [Running the Analysis](#running-the-analysis)
- [Understanding Results](#understanding-results)
- [Troubleshooting](#troubleshooting)

## Quick Start

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the CLI application:**
   ```bash
   python src/bio_project/run.py
   ```

3. **Follow the menu prompts** to ingest data, run analysis, and generate visualizations.

## Data Preparation

### Supported File Formats

#### FASTA Format
```
>sequence_1
ATCGATCGATCG
>sequence_2
GCTAGCTAGCTA
```

#### TSV Format
```tsv
sequence_id	sequence	class
seq_1	ATCGATCGATCG	Healthy
seq_2	GCTAGCTAGCTA	Early
```

### Data Requirements

- **DNA Sequences**: Must contain only A, T, C, G, N characters
- **Minimum Length**: 10 base pairs for reliable feature extraction
- **Format**: Uppercase recommended, but case-insensitive processing
- **Classes**: Optional class labels for supervised learning

## Running the Analysis

### Step 1: Data Ingestion

1. Launch the CLI: `python src/bio_project/run.py`
2. Select option `[1] Ingest FASTA/TSV file into database`
3. Enter the path to your data file
4. The system will:
   - Auto-detect file format
   - Parse sequences
   - Extract genomic features
   - Store data in SQLite database

### Step 2: Feature Analysis

1. Select option `[4] Run genomic feature analysis`
2. The system computes:
   - GC/AT content
   - Mutation patterns
   - Sequence complexity
   - K-mer diversity

### Step 3: Generate Predictions

1. Select option `[5] Generate cancer stage predictions`
2. The system uses machine learning to predict cancer stages based on genomic features

### Step 4: Create Visualizations

1. Select option `[7] Create feature distribution plots`
2. Select option `[8] Generate correlation heatmap`
3. Select option `[9] Create stage prediction analysis`
4. Select option `[10] Generate interactive 3D plot`

## Understanding Results

### Genomic Features

- **GC Content**: Percentage of guanine and cytosine bases
- **Mutation Counts**: Number of cancer-associated mutation patterns
- **K-mer Diversity**: Measure of sequence complexity (Shannon entropy)
- **Complexity Score**: Overall sequence complexity metric

### Prediction Results

- **Stages**: Healthy, Early, Intermediate, Advanced
- **Confidence Scores**: Prediction certainty (0-1 scale)
- **Feature Importance**: Which genomic features drive predictions

### Visualizations

- **Distribution Plots**: Feature distributions by cancer stage
- **Correlation Heatmap**: Relationships between genomic features
- **3D Plot**: Interactive exploration of feature space
- **Prediction Analysis**: Model performance metrics

## Advanced Usage

### Python API

```python
from src.bio_project.sequence_db import GenomicDB
from src.bio_project.ingest_fasta import GenomicAnalyzer
from src.bio_project.visualizer import GenomicVisualizer

# Initialize components
db = GenomicDB()
analyzer = GenomicAnalyzer()
visualizer = GenomicVisualizer()

# Process data
sequences = analyzer.parse_fasta_file("data/sequences.fasta")
for seq_id, sequence in sequences:
    features = analyzer.extract_genomic_features(sequence)
    db.insert_sequence(seq_id, sequence)
    db.insert_genomic_features(seq_id, features)

# Generate visualizations
visualizer.create_feature_distribution_plots()
visualizer.create_correlation_heatmap()
```

### Custom Analysis

```python
# Load data
features_df = db.get_genomic_features()
predictions_df = db.get_stage_predictions()

# Perform custom analysis
import pandas as pd
merged_df = features_df.merge(predictions_df, on='sequence_id')

# Calculate correlations
correlations = merged_df.corr()
print(correlations['confidence_score'].sort_values(ascending=False))
```

## Jupyter Notebook Analysis

1. Open `examples/my_bio_project.ipynb`
2. Execute cells in order
3. Customize analysis as needed
4. Add your own visualizations

## Troubleshooting

### Common Issues

#### "File not found" Error
- Ensure file path is correct
- Use absolute paths if relative paths fail
- Check file permissions

#### "No data available" Message
- Verify file format (FASTA or TSV)
- Check that sequences contain valid DNA characters
- Ensure minimum sequence length (10+ bp)

#### Database Errors
- Check write permissions in current directory
- Ensure SQLite is available
- Try deleting `genomic_data.db` and re-running

#### Visualization Errors
- Install all required packages
- Check matplotlib backend compatibility
- Ensure write permissions for plots directory

### Performance Tips

- **Large Datasets**: Process in batches
- **Memory Usage**: Use pandas chunking for very large files
- **Database Performance**: Index frequently queried columns
- **Visualization**: Reduce plot complexity for large datasets

### Getting Help

- Check the [API Reference](API_REFERENCE.md)
- Review the [README](README.md)
- Examine example code in `examples/`
- Check existing issues and discussions

## Best Practices

1. **Data Quality**: Validate sequences before processing
2. **Version Control**: Track changes to analysis parameters
3. **Documentation**: Document custom modifications
4. **Reproducibility**: Use fixed random seeds for consistent results
5. **Validation**: Cross-validate predictions on held-out data

## Extension Ideas

- **Custom Features**: Add domain-specific genomic features
- **Alternative Models**: Implement SVM, neural networks, etc.
- **Clinical Integration**: Validate against clinical datasets
- **Real-time Analysis**: Adapt for streaming sequence data
- **Multi-species**: Extend to other organisms