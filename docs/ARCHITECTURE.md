# 🏗️ Genomic Cancer Prediction Architecture

This document describes the system architecture and design patterns used in the Genomic Cancer Prediction project.

## System Overview

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Input Data    │───▶│  Data Ingestion │───▶│   SQLite DB     │
│ (FASTA/TSV)     │    │   & Analysis    │    │ (Sequences &    │
└─────────────────┘    └─────────────────┘    │  Features)      │
                                              └─────────────────┘
                                                       │
                                                       ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│  ML Prediction  │◀───│   Feature Store  │───▶│  Visualization │
│   Engine        │    │                 │    │   Dashboard     │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## Core Components

### 1. Data Layer (`sequence_db.py`)

**Purpose**: Persistent storage and retrieval of genomic data

**Components**:
- `GenomicDB` class: SQLite database interface
- Tables: sequences, genomic_features, stage_predictions, kmer_analysis

**Responsibilities**:
- Schema management
- CRUD operations
- Data integrity
- Query optimization

### 2. Analysis Layer (`ingest_fasta.py`)

**Purpose**: Data processing and feature extraction

**Components**:
- `GenomicAnalyzer` class: Feature extraction engine
- File parsers: FASTA and TSV format support
- Feature calculators: GC content, mutations, complexity metrics

**Responsibilities**:
- File format detection
- Sequence parsing
- Feature computation
- Data validation

### 3. Visualization Layer (`visualizer.py`)

**Purpose**: Data presentation and analysis visualization

**Components**:
- `GenomicVisualizer` class: Plotting engine
- Multiple plot types: distributions, heatmaps, 3D plots
- Interactive dashboards

**Responsibilities**:
- Chart generation
- Statistical visualization
- Interactive exploration
- Export functionality

### 4. Interface Layer (`run.py`)

**Purpose**: User interaction and workflow orchestration

**Components**:
- `GenomicCLI` class: Command-line interface
- Menu system
- Workflow coordination

**Responsibilities**:
- User input handling
- Process orchestration
- Error reporting
- Progress indication

## Data Flow

```
1. Input Files ──▶ 2. File Parsing ──▶ 3. Feature Extraction ──▶ 4. Database Storage
      │                     │                        │                        │
      ▼                     ▼                        ▼                        ▼
   FASTA/TSV          (header, sequence)        feature_dict           SQLite tables
   files              tuples                    dictionaries            (sequences,
                                                                       features,
                                                                       predictions)
```

## Design Patterns

### Repository Pattern
- `GenomicDB` encapsulates all database operations
- Clean separation between data access and business logic
- Consistent API for data operations

### Strategy Pattern
- Multiple file parsers (FASTA, TSV) implement common interface
- Feature extraction algorithms can be swapped
- Visualization backends are interchangeable

### Factory Pattern
- Database connections created on demand
- Visualizer instances configured with database paths
- CLI commands instantiate appropriate handlers

### Observer Pattern
- Database changes trigger visualization updates
- Analysis completion notifies dependent processes
- Error conditions propagate through layers

## Class Hierarchy

```
GenomicDB
├── init_database()
├── insert_sequence()
├── insert_genomic_features()
├── insert_stage_prediction()
├── get_all_sequences()
├── get_genomic_features()
├── get_stage_predictions()
└── get_summary_stats()

GenomicAnalyzer
├── parse_fasta_file()
├── parse_tsv_file()
├── detect_file_format()
├── extract_genomic_features()
├── _calculate_kmer_diversity()
├── _calculate_mutation_clustering()
└── _calculate_complexity_score()

GenomicVisualizer
├── create_feature_distribution_plots()
├── create_correlation_heatmap()
├── create_stage_prediction_analysis()
├── create_interactive_3d_plot()
└── create_genomic_summary_dashboard()

GenomicCLI
├── display_banner()
├── display_menu()
├── ingest_file()
├── view_database_summary()
├── export_data()
├── run_feature_analysis()
├── generate_predictions()
├── view_correlations()
└── create_visualizations()
```

## Database Schema

### sequences table
```sql
CREATE TABLE sequences (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    sequence_id TEXT UNIQUE NOT NULL,
    sequence TEXT NOT NULL,
    length INTEGER,
    source_file TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### genomic_features table
```sql
CREATE TABLE genomic_features (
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
);
```

### stage_predictions table
```sql
CREATE TABLE stage_predictions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    sequence_id TEXT,
    predicted_stage TEXT,
    confidence_score REAL,
    model_version TEXT,
    prediction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (sequence_id) REFERENCES sequences (sequence_id)
);
```

## Error Handling Strategy

### Layer-specific Error Handling
- **Data Layer**: Database connection errors, constraint violations
- **Analysis Layer**: File parsing errors, invalid sequence data
- **Visualization Layer**: Plotting backend errors, data availability
- **Interface Layer**: User input validation, workflow errors

### Error Propagation
- Exceptions caught at appropriate layers
- User-friendly error messages
- Graceful degradation where possible
- Logging for debugging

## Performance Considerations

### Database Optimization
- Connection pooling (per-operation connections)
- Indexed foreign keys
- Batch insert operations
- Query result caching

### Memory Management
- Streaming file processing
- Chunked data operations
- Garbage collection hints
- Memory-efficient data structures

### Computational Efficiency
- Vectorized operations with NumPy
- Optimized algorithms for feature extraction
- Parallel processing where applicable
- Caching of expensive computations

## Security Considerations

### Data Protection
- No sensitive data handling
- Local database storage
- No network communications
- File permission checks

### Input Validation
- DNA sequence character validation
- File format verification
- Path traversal prevention
- Size limits on input data

## Testing Strategy

### Unit Tests
- Individual method testing
- Mock database connections
- Synthetic data generation
- Edge case coverage

### Integration Tests
- End-to-end pipeline testing
- Database operations
- File I/O operations
- Visualization output

### Performance Tests
- Large dataset handling
- Memory usage monitoring
- Execution time benchmarking
- Scalability testing

## Deployment Considerations

### Environment Setup
- Python virtual environment
- Dependency management with pip
- Platform-specific requirements
- GPU acceleration options

### Distribution
- Source code packaging
- Wheel distribution
- Docker containerization
- Cloud deployment options

## Future Extensions

### Modular Design Benefits
- Easy addition of new file formats
- Pluggable ML algorithms
- Custom visualization types
- Extended database backends

### Scalability Improvements
- Distributed processing
- Cloud database integration
- Real-time streaming
- API service layer