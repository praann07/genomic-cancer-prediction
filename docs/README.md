# 🧬 Genomic Cancer Stage Prediction

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Bioinformatics](https://img.shields.io/badge/Bioinformatics-Cancer%20Prediction-green.svg)](https://en.wikipedia.org/wiki/Bioinformatics)
[![Machine Learning](https://img.shields.io/badge/ML-Scikit--Learn-orange.svg)](https://scikit-learn.org/)
[![Stars](https://img.shields.io/github/stars/yourusername/genomic-cancer-prediction?style=social)](https://github.com/yourusername/genomic-cancer-prediction)

> **🧬 Revolutionizing Cancer Research: Predict cancer stages from DNA sequences using cutting-edge bioinformatics and machine learning. Transform genomic data into life-saving insights with our open-source pipeline that bridges biology and AI.**

<p align="center">
  <img src="https://raw.githubusercontent.com/yourusername/genomic-cancer-prediction/main/demo.gif" alt="Genomic Cancer Prediction Demo" width="800">
</p>

<p align="center">
  <em>Watch the interactive 3D visualization of genomic features predicting cancer stages in real-time</em>
</p>

## 📋 Table of Contents
- [Overview](#overview)
- [Key Features](#key-features)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Usage Examples](#usage-examples)
- [Results & Visualizations](#results--visualizations)
- [Dataset](#dataset)
- [Analysis Methodology](#analysis-methodology)
- [Contributing](#contributing)
- [License](#license)
- [Citations](#citations)

## 🎯 Overview

This bioinformatics machine learning project predicts cancer stages from DNA sequence genomic features using scientifically meaningful approaches. It demonstrates the transformation from rule-based thresholding to genuine machine learning pattern discovery in cancer genomics, bridging bioinformatics and AI for interpretable biological insights.

**Keywords**: bioinformatics, cancer prediction, DNA sequencing, genomic features, machine learning, mutation analysis, GC content, k-mer diversity, cancer staging, chimpanzee genomics, scikit-learn, pandas, matplotlib, seaborn, plotly.

### Before vs After Approach
- **Before**: Direct mutation count → stage mapping (100% accuracy, no insight)
- **After**: Multiple genomic features → ML prediction (realistic accuracy ~70-85%, biological insight)

## ✨ Key Features

- **🧬 Genomic Feature Extraction**: GC content, sequence complexity, mutation clustering, k-mer diversity analysis
- **🏷️ Independent Labeling**: Multi-factor staging system avoiding circular dependencies
- **📊 Robust Evaluation**: Cross-validation, stratified sampling, proper class imbalance handling
- **🔍 Feature Importance**: Identifies which genomic properties drive cancer predictions
- **🧪 Biological Insight**: Discovers meaningful genomic patterns with scientific interpretation
- **📈 Interactive Visualizations**: 3D plots, correlation heatmaps, stage prediction analysis
- **🗃️ Database Integration**: SQLite-based storage for scalable genomic data management
- **🔧 CLI Interface**: User-friendly command-line interface for all operations

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Install Dependencies
```bash
# Clone the repository
git clone https://github.com/yourusername/genomic-cancer-prediction.git
cd genomic-cancer-prediction

# Install required packages
pip install -r requirements.txt
```

**Windows Users**: Use `python` instead of `python3` in commands.

### Required Packages
- `pandas` - Data manipulation
- `numpy` - Numerical computing
- `scikit-learn` - Machine learning algorithms
- `matplotlib` - Plotting
- `seaborn` - Statistical visualization
- `plotly` - Interactive plots
- `biopython` - Bioinformatics tools

## 🏃 Quick Start

1. **Run the CLI Application**:
   ```bash
   python src/bio_project/run.py
   ```

2. **Execute the Jupyter Notebook**:
   ```bash
   jupyter notebook examples/my_bio_project.ipynb
   ```

**Note**: On Windows, use `python` instead of `python3`.

3. **Check Project Status**:
   ```bash
   python src/bio_project/check_status.py
   ```

## 📖 Usage Examples

### Basic Workflow
```python
from src.bio_project import GenomicAnalyzer, GenomicVisualizer

# Load and analyze DNA sequences
analyzer = GenomicAnalyzer()
features = analyzer.extract_genomic_features("ATCGATCG...")

# Visualize results
visualizer = GenomicVisualizer()
visualizer.create_feature_distribution_plots()
```

### CLI Commands
```bash
# Ingest data
python src/bio_project/run.py  # Select option 1

# Generate predictions
python src/bio_project/run.py  # Select option 2

# Create visualizations
python src/bio_project/run.py  # Select option 3
```

## 📊 Results & Visualizations

### Genomic Feature Distributions
![Feature Distributions](./data/plots/genomic_features_overview.png)

### Correlation Heatmap
![Correlation Heatmap](./data/plots/correlation_heatmap.png)

### Cancer Stage Predictions
![Stage Predictions](./data/plots/stage_prediction_analysis.png)

### Interactive 3D Dashboard
![3D Plot](./data/plots/interactive_3d_plot.html)

*Click on the HTML link above to explore the interactive 3D visualization of genomic features across cancer stages.*

## 🗂️ Dataset

- **Input File**: `data/chimpanzee.tsv` (tab-separated DNA sequences)
- **Format**: Sequence ID, DNA Sequence, Cancer Class
- **Size**: 1,683 sequences
- **Features Extracted**: 7 genomic properties per sequence
- **Labels**: 4-stage cancer progression (Healthy → Early → Intermediate → Advanced)

## 🔬 Analysis Methodology

1. **Remove Circularity**: Eliminate direct mutation_count → stage mapping
2. **Add Genomic Features**: GC%, k-mer diversity, mutation clustering
3. **Independent Labels**: Multi-factor staging system
4. **Proper Evaluation**: Cross-validation, stratified sampling
5. **Feature Importance**: Discover predictive genomic properties
6. **Biological Insights**: Interpret results scientifically

### Expected Results
- Realistic accuracy (~70-85%, not perfect 100%)
- Feature importance rankings showing biological relevance
- Confusion matrix with interpretable patterns
- Scientific insights about genomic predictors

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details.

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 📚 Citations

If you use this project in your research, please cite:

```bibtex
@software{genomic_cancer_prediction,
  title = {Genomic Cancer Stage Prediction},
  author = {Your Name},
  year = {2024},
  url = {https://github.com/yourusername/genomic-cancer-prediction}
}
```

### Related Research
- [STEM Cells Paper](docs/10.1002@stem.5530130206.pdf) - Reference publication
- Biopython: Cock et al., 2009
- Scikit-learn: Pedregosa et al., 2011

## 🔗 Links
- [GitHub Repository](https://github.com/yourusername/genomic-cancer-prediction)
- [Documentation](docs/)
- [Issue Tracker](https://github.com/yourusername/genomic-cancer-prediction/issues)
- [Discussions](https://github.com/yourusername/genomic-cancer-prediction/discussions)

---

**Built with ❤️ for advancing cancer research through bioinformatics and machine learning**

## 🏷️ Topics

`bioinformatics` `cancer-research` `dna-sequencing` `machine-learning` `genomics` `python` `scikit-learn` `data-visualization` `cancer-prediction` `genetic-analysis` `biotechnology` `healthcare-ai` `computational-biology` `sequence-analysis` `mutation-detection` `cancer-genomics` `predictive-modeling` `biomedical-data` `dna-analysis` `cancer-staging`
