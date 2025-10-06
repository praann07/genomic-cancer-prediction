"""
Interactive CLI Interface for Genomic Cancer Analysis Project
Provides menu-driven access to all project functionality
"""

import os
import sys
from pathlib import Path
from sequence_db import GenomicDB
from ingest_fasta import ingest_sequences_to_db, GenomicAnalyzer
from visualizer import GenomicVisualizer
import pandas as pd

class GenomicCLI:
    def __init__(self):
        """Initialize CLI interface"""
        self.db_path = "data/genomic_data.db"
        self.db = GenomicDB(self.db_path)
        self.visualizer = GenomicVisualizer(self.db_path)
        
    def display_banner(self) -> None:
        """Display welcome banner"""
        banner = """
        ╔═══════════════════════════════════════════════════════════════╗
        ║           🧬 GENOMIC CANCER ANALYSIS PIPELINE 🧬             ║
        ║                                                               ║
        ║  A comprehensive bioinformatics tool for cancer stage        ║
        ║  prediction based on genomic sequence analysis               ║
        ╚═══════════════════════════════════════════════════════════════╝
        """
        print(banner)
    
    def display_menu(self) -> None:
        """Display main menu options"""
        menu = """
        ═══════════════════ MAIN MENU ═══════════════════════
        
        📁 DATA MANAGEMENT
        [1] Ingest FASTA/TSV file into database
        [2] View database summary
        [3] Export data to CSV
        
        🔬 ANALYSIS
        [4] Run genomic feature analysis
        [5] Generate cancer stage predictions
        [6] View feature correlations
        
        📊 VISUALIZATIONS
        [7] Create feature distribution plots
        [8] Generate correlation heatmap
        [9] Create stage prediction analysis
        [10] Generate interactive 3D plot
        [11] Create comprehensive dashboard
        [12] Generate ALL visualizations
        
        🛠️  UTILITIES
        [13] Reset database
        [14] Check system requirements
        [15] Help & Documentation
        
        [0] Exit
        
        ════════════════════════════════════════════════════════
        """
        print(menu)
    
    def get_user_choice(self):
        """Get and validate user choice"""
        try:
            choice = int(input("Enter your choice (0-15): ").strip())
            return choice
        except ValueError:
            print("❌ Please enter a valid number!")
            return -1
    
    def ingest_file(self):
        """Handle file ingestion"""
        print("\n🔄 FILE INGESTION")
        print("Supported formats: .fasta, .fa, .txt, .tsv")
        print("💡 Tip: Files are typically located in the 'data/' directory")
        print("   Examples: data/chimpanzee.tsv, data/sequence.fasta")
        
        file_path = input("Enter file path: ").strip()
        
        # Check if file exists as entered
        if not os.path.exists(file_path):
            # Try in data/ directory
            data_path = os.path.join("data", file_path)
            if os.path.exists(data_path):
                file_path = data_path
                print(f"📂 Found file in data directory: {file_path}")
            else:
                print(f"❌ File not found: {file_path}")
                print("   Please check the file path or ensure the file exists in the data/ directory")
                return
        
        print(f"📂 Processing file: {file_path}")
        try:
            ingest_sequences_to_db(file_path, self.db_path)
            print("✅ File ingestion completed successfully!")
        except Exception as e:
            print(f"❌ Error during ingestion: {e}")
    
    def view_database_summary(self):
        """Display database summary statistics"""
        print("\n📊 DATABASE SUMMARY")
        print("═" * 50)
        
        try:
            stats = self.db.get_summary_stats()
            
            print(f"📋 Total Sequences: {stats.get('sequences_count', 0)}")
            print(f"🧬 Analyzed Features: {stats.get('genomic_features_count', 0)}")
            print(f"🎯 Stage Predictions: {stats.get('stage_predictions_count', 0)}")
            print(f"📏 Average Sequence Length: {stats.get('avg_sequence_length', 0):.0f} bp")
            
            print("\n🏥 STAGE DISTRIBUTION:")
            stage_dist = stats.get('stage_distribution', {})
            total_predictions = sum(stage_dist.values()) if stage_dist else 0
            
            for stage, count in stage_dist.items():
                percentage = (count / total_predictions) * 100 if total_predictions > 0 else 0
                print(f"  {stage}: {count} ({percentage:.1f}%)")
                
        except Exception as e:
            print(f"❌ Error retrieving database summary: {e}")
    
    def export_data(self):
        """Export database data to CSV files"""
        print("\n💾 EXPORT DATA TO CSV")
        
        export_dir = Path("data/exports")
        export_dir.mkdir(exist_ok=True)
        
        try:
            # Export sequences
            sequences_df = self.db.get_all_sequences()
            sequences_df.to_csv(export_dir / "sequences.csv", index=False)
            print(f"✅ Sequences exported: {export_dir}/sequences.csv")
            
            # Export features
            features_df = self.db.get_genomic_features()
            features_df.to_csv(export_dir / "genomic_features.csv", index=False)
            print(f"✅ Features exported: {export_dir}/genomic_features.csv")
            
            # Export predictions
            predictions_df = self.db.get_stage_predictions()
            predictions_df.to_csv(export_dir / "stage_predictions.csv", index=False)
            print(f"✅ Predictions exported: {export_dir}/stage_predictions.csv")
            
            print(f"\n📁 All files exported to: {export_dir.absolute()}")
            
        except Exception as e:
            print(f"❌ Error exporting data: {e}")
    
    def run_feature_analysis(self):
        """Run genomic feature analysis"""
        print("\n🔬 GENOMIC FEATURE ANALYSIS")
        
        try:
            features_df = self.db.get_genomic_features()
            
            if features_df.empty:
                print("❌ No feature data available. Please ingest sequences first.")
                return
            
            print(f"📊 Analyzing {len(features_df)} sequences...")
            
            # Basic statistics
            print("\n📈 FEATURE STATISTICS:")
            numeric_cols = ['gc_content', 'at_content', 'total_mutations', 'kmer_diversity']
            stats = features_df[numeric_cols].describe()
            print(stats.round(2))
            
            # Top sequences by mutation count
            print("\n🧬 TOP 10 SEQUENCES BY MUTATION COUNT:")
            top_mutations = features_df.nlargest(10, 'total_mutations')[['sequence_id', 'total_mutations', 'gc_content']]
            print(top_mutations.to_string(index=False))
            
        except Exception as e:
            print(f"❌ Error in feature analysis: {e}")
    
    def generate_predictions(self):
        """Generate new stage predictions for existing sequences"""
        print("\n🎯 GENERATING STAGE PREDICTIONS")
        
        try:
            # Get sequences without predictions
            all_sequences = self.db.get_all_sequences()
            existing_predictions = self.db.get_stage_predictions()
            
            if all_sequences.empty:
                print("❌ No sequences found. Please ingest data first.")
                return
            
            # Get sequences that need predictions
            predicted_ids = set(existing_predictions['sequence_id'].tolist())
            sequences_to_predict = all_sequences[~all_sequences['sequence_id'].isin(predicted_ids)]
            
            if sequences_to_predict.empty:
                print("✅ All sequences already have predictions!")
                return
            
            print(f"🔄 Generating predictions for {len(sequences_to_predict)} sequences...")
            
            analyzer = GenomicAnalyzer()
            predictions_made = 0
            
            for _, row in sequences_to_predict.iterrows():
                # Extract features and predict stage
                features = analyzer.extract_genomic_features(row['sequence'])
                stage = analyzer.create_independent_stage(features)
                confidence = 0.85  # Default confidence
                
                # Store prediction
                if self.db.insert_stage_prediction(row['sequence_id'], stage, confidence):
                    predictions_made += 1
            
            print(f"✅ Generated {predictions_made} new predictions!")
            
        except Exception as e:
            print(f"❌ Error generating predictions: {e}")
    
    def view_correlations(self):
        """Display feature correlation analysis"""
        print("\n🔗 FEATURE CORRELATION ANALYSIS")
        
        try:
            features_df = self.db.get_genomic_features()
            
            if features_df.empty:
                print("❌ No feature data available.")
                return
            
            # Calculate correlations
            numeric_cols = ['gc_content', 'at_content', 'total_mutations', 'kmer_diversity', 'complexity_score']
            correlations = features_df[numeric_cols].corr()
            
            print("\n📊 CORRELATION MATRIX:")
            print(correlations.round(3))
            
            # Find strongest correlations
            print("\n🔍 STRONGEST CORRELATIONS:")
            corr_pairs = []
            for i in range(len(correlations.columns)):
                for j in range(i+1, len(correlations.columns)):
                    corr_value = correlations.iloc[i, j]
                    corr_pairs.append((correlations.columns[i], correlations.columns[j], corr_value))
            
            # Sort by absolute correlation
            corr_pairs.sort(key=lambda x: abs(x[2]), reverse=True)
            
            for feature1, feature2, corr in corr_pairs[:5]:
                print(f"  {feature1} ↔ {feature2}: {corr:.3f}")
                
        except Exception as e:
            print(f"❌ Error in correlation analysis: {e}")
    
    def create_visualizations(self, viz_type="all"):
        """Create various types of visualizations"""
        print(f"\n📊 CREATING VISUALIZATIONS ({viz_type.upper()})")
        
        try:
            if viz_type == "distributions":
                self.visualizer.create_feature_distribution_plots()
            elif viz_type == "heatmap":
                self.visualizer.create_correlation_heatmap()
            elif viz_type == "predictions":
                self.visualizer.create_stage_prediction_analysis()
            elif viz_type == "3d":
                self.visualizer.create_interactive_3d_plot()
            elif viz_type == "dashboard":
                self.visualizer.create_genomic_summary_dashboard()
            elif viz_type == "all":
                self.visualizer.generate_all_visualizations()
            
            print("✅ Visualizations created successfully!")
            
        except Exception as e:
            print(f"❌ Error creating visualizations: {e}")
    
    def reset_database(self):
        """Reset the database"""
        print("\n⚠️  DATABASE RESET")
        confirm = input("Are you sure you want to delete all data? (yes/no): ").strip().lower()
        
        if confirm == "yes":
            try:
                if os.path.exists(self.db_path):
                    os.remove(self.db_path)
                self.db = GenomicDB(self.db_path)  # Reinitialize
                print("✅ Database reset successfully!")
            except Exception as e:
                print(f"❌ Error resetting database: {e}")
        else:
            print("❌ Database reset cancelled.")
    
    def check_requirements(self):
        """Check system requirements"""
        print("\n🛠️  SYSTEM REQUIREMENTS CHECK")
        print("═" * 40)
        
        required_packages = [
            'pandas', 'numpy', 'matplotlib', 'seaborn', 
            'scikit-learn', 'plotly', 'sqlite3'
        ]
        
        missing_packages = []
        
        for package in required_packages:
            try:
                if package == 'sqlite3':
                    import sqlite3
                else:
                    __import__(package)
                print(f"✅ {package}")
            except ImportError:
                print(f"❌ {package} - MISSING")
                missing_packages.append(package)
        
        if missing_packages:
            print(f"\n📦 Install missing packages with:")
            print(f"pip install {' '.join(missing_packages)}")
        else:
            print("\n✅ All requirements satisfied!")
    
    def show_help(self):
        """Display help and documentation"""
        help_text = """
        🔗 GENOMIC CANCER ANALYSIS PIPELINE - HELP
        ═══════════════════════════════════════════
        
        📋 WORKFLOW:
        1. Ingest sequences (option 1)
        2. View database summary (option 2) 
        3. Run analysis (options 4-6)
        4. Create visualizations (options 7-12)
        
        📁 SUPPORTED FILE FORMATS:
        - FASTA (.fasta, .fa): Standard sequence format
        - TSV (.txt, .tsv): Tab-separated with 'sequence' column
        
        🧬 FEATURES ANALYZED:
        - GC/AT content composition
        - Cancer gene mutations (TP53, BRCA1)
        - K-mer diversity (sequence complexity)
        - Mutation clustering patterns
        
        🎯 CANCER STAGES:
        - Healthy: Low risk profile
        - Early: Initial mutations detected
        - Intermediate: Moderate risk factors
        - Advanced: High mutation burden
        
        📊 VISUALIZATIONS:
        - Feature distributions by stage
        - Correlation heatmaps
        - Interactive 3D plots
        - Comprehensive dashboards
        
        📧 For support: Check README.md
        """
        print(help_text)
    
    def run(self):
        """Main CLI loop"""
        self.display_banner()
        
        while True:
            self.display_menu()
            choice = self.get_user_choice()
            
            if choice == 0:
                print("\n👋 Thank you for using Genomic Cancer Analysis Pipeline!")
                break
            elif choice == 1:
                self.ingest_file()
            elif choice == 2:
                self.view_database_summary()
            elif choice == 3:
                self.export_data()
            elif choice == 4:
                self.run_feature_analysis()
            elif choice == 5:
                self.generate_predictions()
            elif choice == 6:
                self.view_correlations()
            elif choice == 7:
                self.create_visualizations("distributions")
            elif choice == 8:
                self.create_visualizations("heatmap")
            elif choice == 9:
                self.create_visualizations("predictions")
            elif choice == 10:
                self.create_visualizations("3d")
            elif choice == 11:
                self.create_visualizations("dashboard")
            elif choice == 12:
                self.create_visualizations("all")
            elif choice == 13:
                self.reset_database()
            elif choice == 14:
                self.check_requirements()
            elif choice == 15:
                self.show_help()
            elif choice == -1:
                continue  # Invalid input, show menu again
            else:
                print("❌ Invalid choice! Please select 0-15.")
            
            input("\n⏸️  Press Enter to continue...")


if __name__ == "__main__":
    try:
        cli = GenomicCLI()
        cli.run()
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        print("Please check your installation and try again.")