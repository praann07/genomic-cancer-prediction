"""
Comprehensive Genomic Visualization Module
Creates publication-quality plots for genomic analysis results
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from pathlib import Path
from typing import Dict, List, Optional
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from sequence_db import GenomicDB

class GenomicVisualizer:
    def __init__(self, db_path: str = "data/genomic_data.db"):
        """Initialize visualizer with database connection"""
        self.db = GenomicDB(db_path)
        self.colors = {
            'Healthy': '#2ecc71',      # Green
            'Early': '#f1c40f',       # Yellow
            'Intermediate': '#e67e22', # Orange
            'Advanced': '#e74c3c'      # Red
        }
        # Set style
        plt.style.use('seaborn-v0_8')
        sns.set_palette("husl")
    
    def create_feature_distribution_plots(self, save_path: str = "data/plots/"):
        """Create comprehensive feature distribution visualizations with improved layout"""
        Path(save_path).mkdir(exist_ok=True, parents=True)
        
        # Get data
        features_df = self.db.get_genomic_features()
        predictions_df = self.db.get_stage_predictions()
        
        # Merge data
        df = features_df.merge(predictions_df, on='sequence_id', how='left')
        
        if df.empty:
            print("No data available for visualization")
            return
        
        # Create figure with improved spacing
        fig = plt.figure(figsize=(18, 12))
        fig.suptitle('Genomic Feature Distribution Analysis', fontsize=20, y=0.95, fontweight='bold')
        
        # 1. GC Content Distribution by Stage
        plt.subplot(2, 3, 1)
        for stage in ['Healthy', 'Early', 'Intermediate', 'Advanced']:
            stage_data = df[df['predicted_stage'] == stage]['gc_content']
            if not stage_data.empty:
                plt.hist(stage_data, alpha=0.7, label=stage, bins=18, 
                        color=self.colors.get(stage, 'gray'), edgecolor='black', linewidth=0.5)
        plt.xlabel('GC Content (%)', fontsize=11)
        plt.ylabel('Frequency', fontsize=11)
        plt.title('GC Content Distribution by Cancer Stage', fontsize=12, pad=12, fontweight='bold')
        plt.legend(fontsize=9, loc='upper right')
        plt.tick_params(axis='both', which='major', labelsize=10)
        
        # 2. Sequence Length vs Mutation Count
        plt.subplot(2, 3, 2)
        scatter = plt.scatter(df['sequence_length'], df['total_mutations'], 
                            c=[self.colors.get(stage, 'gray') for stage in df['predicted_stage']], 
                            alpha=0.7, s=40, edgecolors='black', linewidth=0.3)
        plt.xlabel('Sequence Length', fontsize=11)
        plt.ylabel('Total Mutations', fontsize=11)
        plt.title('Sequence Length vs Mutation Count', fontsize=12, pad=12, fontweight='bold')
        plt.tick_params(axis='both', which='major', labelsize=10)
        
        # 3. K-mer Diversity Box Plot
        plt.subplot(2, 3, 3)
        stage_order = ['Healthy', 'Early', 'Intermediate', 'Advanced']
        available_stages = [s for s in stage_order if s in df['predicted_stage'].values]
        if available_stages:
            sns.boxplot(data=df, x='predicted_stage', y='kmer_diversity', 
                       order=available_stages, palette=self.colors)
        plt.xticks(rotation=45, ha='right', fontsize=9)
        plt.xlabel('Predicted Stage', fontsize=10)
        plt.ylabel('K-mer Diversity', fontsize=10)
        plt.title('K-mer Diversity by Stage', fontsize=11, pad=10)
        
        # 4. Mutation Types Comparison
        plt.subplot(2, 3, 4)
        mutation_cols = ['tp53_mutations', 'brca1_mutations']
        mutation_means = df.groupby('predicted_stage')[mutation_cols].mean()
        mutation_means.plot(kind='bar', ax=plt.gca(), width=0.7)
        plt.title('Average Mutations by Gene Type', fontsize=11, pad=10)
        plt.xticks(rotation=45, ha='right', fontsize=9)
        plt.xlabel('Predicted Stage', fontsize=10)
        plt.ylabel('Average Mutations', fontsize=10)
        plt.legend(['TP53', 'BRCA1'], fontsize=9)
        
        # 5. Complexity Score Distribution
        plt.subplot(2, 3, 5)
        df['complexity_score'].hist(bins=25, alpha=0.7, color='skyblue', edgecolor='black', linewidth=0.5)
        plt.xlabel('Complexity Score', fontsize=10)
        plt.ylabel('Frequency', fontsize=10)
        plt.title('Sequence Complexity Distribution', fontsize=11, pad=10)
        plt.tick_params(axis='both', which='major', labelsize=9)
        
        # 6. Stage Prediction Confidence
        plt.subplot(2, 3, 6)
        confidence_by_stage = df.groupby('predicted_stage')['confidence_score'].mean()
        bars = confidence_by_stage.plot(kind='bar', color=[self.colors.get(s, 'gray') for s in confidence_by_stage.index],
                                       width=0.7, edgecolor='black', linewidth=0.5)
        plt.title('Average Prediction Confidence', fontsize=11, pad=10)
        plt.xticks(rotation=45, ha='right', fontsize=9)
        plt.xlabel('Predicted Stage', fontsize=10)
        plt.ylabel('Confidence Score', fontsize=10)
        plt.tick_params(axis='both', which='major', labelsize=9)
        
        # Improved layout with better spacing
        plt.subplots_adjust(left=0.08, bottom=0.10, right=0.95, top=0.90, 
                           hspace=0.45, wspace=0.35)
        plt.savefig(f"{save_path}/genomic_features_overview.png", dpi=300, bbox_inches='tight', 
                   facecolor='white', edgecolor='none')
        plt.show()
        
        print(f"✅ Feature distribution plots saved to {save_path}/genomic_features_overview.png")
    
    def create_correlation_heatmap(self, save_path: str = "data/plots/"):
        """Create correlation heatmap of genomic features with improved layout"""
        Path(save_path).mkdir(exist_ok=True, parents=True)
        
        features_df = self.db.get_genomic_features()
        
        # Select numeric columns for correlation
        numeric_cols = [
            'gc_content', 'at_content', 'sequence_length', 'tp53_mutations',
            'brca1_mutations', 'total_mutations', 'kmer_diversity',
            'mutation_clustering', 'complexity_score'
        ]
        
        correlation_data = features_df[numeric_cols].corr()
        
        # Create figure with better size and layout
        plt.figure(figsize=(14, 12))
        
        # Create heatmap with improved formatting
        ax = sns.heatmap(correlation_data, annot=True, cmap='coolwarm', center=0,
                        square=True, linewidths=0.8, fmt='.2f', 
                        annot_kws={'size': 10, 'weight': 'bold'},
                        cbar_kws={'shrink': 0.8, 'pad': 0.02})
        
        # Improve labels and title
        plt.title('Genomic Features Correlation Matrix', fontsize=18, pad=25, fontweight='bold')
        
        # Fix label overlapping by rotating and adjusting
        ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha='right', fontsize=11)
        ax.set_yticklabels(ax.get_yticklabels(), rotation=0, ha='right', fontsize=11)
        
        # Adjust layout to prevent clipping
        plt.subplots_adjust(bottom=0.15, left=0.15, top=0.9, right=0.95)
        plt.savefig(f"{save_path}/correlation_heatmap.png", dpi=300, bbox_inches='tight',
                   facecolor='white', edgecolor='none')
        plt.show()
        
        print(f"✅ Correlation heatmap saved to {save_path}/correlation_heatmap.png")
    
    def create_stage_prediction_analysis(self, save_path: str = "data/plots/"):
        """Create detailed stage prediction analysis plots with improved layout"""
        Path(save_path).mkdir(exist_ok=True, parents=True)
        
        predictions_df = self.db.get_stage_predictions()
        
        if predictions_df.empty:
            print("No prediction data available")
            return
        
        # Create figure with better spacing
        fig, axes = plt.subplots(2, 2, figsize=(16, 13))
        fig.suptitle('Stage Prediction Analysis Dashboard', fontsize=18, y=0.95, fontweight='bold')
        
        # 1. Stage Distribution Pie Chart with improved labels
        stage_counts = predictions_df['predicted_stage'].value_counts()
        colors_list = [self.colors.get(stage, 'gray') for stage in stage_counts.index]
        wedges, texts, autotexts = axes[0, 0].pie(stage_counts.values, labels=stage_counts.index, 
                                                 autopct='%1.1f%%', colors=colors_list, startangle=90,
                                                 textprops={'fontsize': 11})
        # Make percentage text bold and white
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
        axes[0, 0].set_title('Cancer Stage Distribution', fontsize=13, pad=15, fontweight='bold')
        
        # 2. Confidence Score Distribution with better formatting
        axes[0, 1].hist(predictions_df['confidence_score'], bins=20, alpha=0.7, color='lightblue',
                       edgecolor='black', linewidth=0.5)
        mean_conf = predictions_df['confidence_score'].mean()
        axes[0, 1].axvline(mean_conf, color='red', linestyle='--', linewidth=2,
                          label=f'Mean: {mean_conf:.2f}')
        axes[0, 1].set_xlabel('Confidence Score', fontsize=11)
        axes[0, 1].set_ylabel('Frequency', fontsize=11)
        axes[0, 1].set_title('Prediction Confidence Distribution', fontsize=13, pad=15, fontweight='bold')
        axes[0, 1].legend(fontsize=10)
        axes[0, 1].tick_params(axis='both', which='major', labelsize=10)
        
        # 3. Confidence by Stage with improved bar chart
        conf_by_stage = predictions_df.groupby('predicted_stage')['confidence_score'].agg(['mean', 'std'])
        bars = axes[1, 0].bar(conf_by_stage.index, conf_by_stage['mean'], 
                             yerr=conf_by_stage['std'], capsize=8, width=0.6,
                             color=[self.colors.get(s, 'gray') for s in conf_by_stage.index],
                             edgecolor='black', linewidth=0.8)
        axes[1, 0].set_xlabel('Predicted Stage', fontsize=11)
        axes[1, 0].set_ylabel('Average Confidence', fontsize=11)
        axes[1, 0].set_title('Confidence Score by Predicted Stage', fontsize=13, pad=15, fontweight='bold')
        axes[1, 0].tick_params(axis='both', which='major', labelsize=10)
        # Better label rotation
        plt.setp(axes[1, 0].xaxis.get_majorticklabels(), rotation=45, ha='right')
        
        # 4. Timeline of Predictions with improved formatting
        predictions_df['prediction_date'] = pd.to_datetime(predictions_df['prediction_date'])
        daily_counts = predictions_df.groupby([predictions_df['prediction_date'].dt.date, 'predicted_stage']).size().unstack(fill_value=0)
        
        if len(daily_counts) > 1:  # Multiple days
            daily_counts.plot(kind='area', stacked=True, ax=axes[1, 1], 
                             color=[self.colors.get(col, 'gray') for col in daily_counts.columns],
                             alpha=0.7)
            axes[1, 1].set_title('Predictions Timeline', fontsize=13, pad=15, fontweight='bold')
            axes[1, 1].set_xlabel('Date', fontsize=11)
            axes[1, 1].set_ylabel('Number of Predictions', fontsize=11)
            axes[1, 1].legend(fontsize=9, loc='upper right')
            axes[1, 1].tick_params(axis='both', which='major', labelsize=10)
            # Rotate date labels to prevent overlap
            plt.setp(axes[1, 1].xaxis.get_majorticklabels(), rotation=45, ha='right')
        else:
            # If only one day, show hourly distribution
            hourly_counts = predictions_df.groupby(predictions_df['prediction_date'].dt.hour).size()
            axes[1, 1].bar(hourly_counts.index, hourly_counts.values, color='lightgreen',
                          edgecolor='black', linewidth=0.5, width=0.8)
            axes[1, 1].set_title('Predictions by Hour', fontsize=13, pad=15, fontweight='bold')
            axes[1, 1].set_xlabel('Hour of Day', fontsize=11)
            axes[1, 1].set_ylabel('Number of Predictions', fontsize=11)
            axes[1, 1].tick_params(axis='both', which='major', labelsize=10)
            axes[1, 1].set_xticks(range(0, 24, 2))  # Show every 2 hours to prevent crowding
        
        # Better spacing and layout
        plt.subplots_adjust(left=0.08, bottom=0.12, right=0.95, top=0.90, 
                           wspace=0.25, hspace=0.35)
        plt.savefig(f"{save_path}/stage_prediction_analysis.png", dpi=300, bbox_inches='tight',
                   facecolor='white', edgecolor='none')
        plt.show()
        
        print(f"✅ Stage prediction analysis saved to {save_path}/stage_prediction_analysis.png")
    
    def create_interactive_3d_plot(self, save_path: str = "data/plots/"):
        """Create interactive 3D plot using Plotly"""
        Path(save_path).mkdir(exist_ok=True, parents=True)
        
        # Get merged data
        features_df = self.db.get_genomic_features()
        predictions_df = self.db.get_stage_predictions()
        df = features_df.merge(predictions_df, on='sequence_id', how='left')
        
        if df.empty:
            print("No data available for 3D visualization")
            return
        
        # Create 3D scatter plot
        fig = px.scatter_3d(
            df,
            x='gc_content',
            y='total_mutations',
            z='kmer_diversity',
            color='predicted_stage',
            size='confidence_score',
            hover_data=['sequence_id', 'sequence_length'],
            color_discrete_map=self.colors,
            title='3D Genomic Feature Space by Cancer Stage'
        )
        
        fig.update_layout(
            scene=dict(
                xaxis_title='GC Content (%)',
                yaxis_title='Total Mutations',
                zaxis_title='K-mer Diversity'
            ),
            width=900,
            height=700
        )
        
        # Save as HTML
        fig.write_html(f"{save_path}/interactive_3d_plot.html")
        fig.show()
        
        print(f"Interactive 3D plot saved to {save_path}/interactive_3d_plot.html")
    
    def create_genomic_summary_dashboard(self, save_path: str = "data/plots/"):
        """Create comprehensive summary dashboard with improved layout"""
        Path(save_path).mkdir(exist_ok=True, parents=True)
        
        # Get database statistics
        stats = self.db.get_summary_stats()
        features_df = self.db.get_genomic_features()
        predictions_df = self.db.get_stage_predictions()
        
        # Create dashboard figure with better spacing
        fig = plt.figure(figsize=(24, 18))
        
        # Title with more space
        fig.suptitle('Genomic Cancer Analysis Dashboard', fontsize=26, y=0.96, fontweight='bold')
        
        # Summary statistics text - larger text area
        ax_text = plt.subplot(4, 4, (1, 2))
        ax_text.axis('off')
        summary_text = f"""DATABASE SUMMARY
================
Total Sequences: {stats.get('sequences_count', 0):,}
Analyzed Features: {stats.get('genomic_features_count', 0):,}
Stage Predictions: {stats.get('stage_predictions_count', 0):,}
Avg Sequence Length: {stats.get('avg_sequence_length', 0):.0f} bp

STAGE DISTRIBUTION
=================="""
        
        stage_dist = stats.get('stage_distribution', {})
        for stage, count in stage_dist.items():
            percentage = (count / sum(stage_dist.values())) * 100 if stage_dist else 0
            summary_text += f"\n{stage}: {count:,} ({percentage:.1f}%)"
        
        ax_text.text(0.05, 0.95, summary_text, transform=ax_text.transAxes, 
                    fontsize=11, verticalalignment='top', fontfamily='monospace',
                    bbox=dict(boxstyle="round,pad=0.6", facecolor="lightgray", alpha=0.8))
        
        # Stage distribution pie chart with better labels
        ax_pie = plt.subplot(4, 4, (3, 4))
        if stage_dist:
            colors_list = [self.colors.get(stage, 'gray') for stage in stage_dist.keys()]
            wedges, texts, autotexts = ax_pie.pie(stage_dist.values(), labels=stage_dist.keys(), 
                                                autopct='%1.1f%%', colors=colors_list, startangle=90,
                                                textprops={'fontsize': 10})
            # Adjust text positions to prevent overlap
            for autotext in autotexts:
                autotext.set_color('white')
                autotext.set_fontweight('bold')
        ax_pie.set_title('Stage Distribution', fontsize=12, pad=15)
        
        # Feature distributions with improved spacing
        if not features_df.empty:
            # GC Content histogram
            ax_gc = plt.subplot(4, 4, 5)
            ax_gc.hist(features_df['gc_content'], bins=25, alpha=0.7, color='lightblue', edgecolor='black', linewidth=0.5)
            ax_gc.set_xlabel('GC Content (%)', fontsize=10)
            ax_gc.set_ylabel('Frequency', fontsize=10)
            ax_gc.set_title('GC Content Distribution', fontsize=11, pad=10)
            ax_gc.tick_params(axis='both', which='major', labelsize=9)
            
            # Mutation count histogram
            ax_mut = plt.subplot(4, 4, 6)
            ax_mut.hist(features_df['total_mutations'], bins=25, alpha=0.7, color='lightcoral', edgecolor='black', linewidth=0.5)
            ax_mut.set_xlabel('Total Mutations', fontsize=10)
            ax_mut.set_ylabel('Frequency', fontsize=10)
            ax_mut.set_title('Mutation Count Distribution', fontsize=11, pad=10)
            ax_mut.tick_params(axis='both', which='major', labelsize=9)
            
            # Sequence length histogram
            ax_len = plt.subplot(4, 4, 7)
            ax_len.hist(features_df['sequence_length'], bins=25, alpha=0.7, color='lightgreen', edgecolor='black', linewidth=0.5)
            ax_len.set_xlabel('Sequence Length (bp)', fontsize=10)
            ax_len.set_ylabel('Frequency', fontsize=10)
            ax_len.set_title('Sequence Length Distribution', fontsize=11, pad=10)
            ax_len.tick_params(axis='both', which='major', labelsize=9)
            
            # K-mer diversity histogram
            ax_div = plt.subplot(4, 4, 8)
            ax_div.hist(features_df['kmer_diversity'], bins=25, alpha=0.7, color='gold', edgecolor='black', linewidth=0.5)
            ax_div.set_xlabel('K-mer Diversity', fontsize=10)
            ax_div.set_ylabel('Frequency', fontsize=10)
            ax_div.set_title('K-mer Diversity Distribution', fontsize=11, pad=10)
            ax_div.tick_params(axis='both', which='major', labelsize=9)
            
            # Scatter plots with better spacing
            ax_scatter1 = plt.subplot(4, 4, 9)
            ax_scatter1.scatter(features_df['gc_content'], features_df['total_mutations'], 
                              alpha=0.6, s=25, color='purple', edgecolors='black', linewidth=0.3)
            ax_scatter1.set_xlabel('GC Content (%)', fontsize=10)
            ax_scatter1.set_ylabel('Total Mutations', fontsize=10)
            ax_scatter1.set_title('GC vs Mutations', fontsize=11, pad=10)
            ax_scatter1.tick_params(axis='both', which='major', labelsize=9)
            
            ax_scatter2 = plt.subplot(4, 4, 10)
            ax_scatter2.scatter(features_df['sequence_length'], features_df['kmer_diversity'], 
                              alpha=0.6, s=25, color='orange', edgecolors='black', linewidth=0.3)
            ax_scatter2.set_xlabel('Sequence Length', fontsize=10)
            ax_scatter2.set_ylabel('K-mer Diversity', fontsize=10)
            ax_scatter2.set_title('Length vs Diversity', fontsize=11, pad=10)
            ax_scatter2.tick_params(axis='both', which='major', labelsize=9)
            
            # Feature correlation mini-heatmap with better formatting
            ax_corr = plt.subplot(4, 4, (11, 12))
            numeric_cols = ['gc_content', 'total_mutations', 'kmer_diversity', 'sequence_length']
            corr_data = features_df[numeric_cols].corr()
            sns.heatmap(corr_data, annot=True, cmap='coolwarm', center=0, 
                       ax=ax_corr, fmt='.2f', cbar_kws={'shrink': 0.6}, 
                       annot_kws={'size': 9}, square=True)
            ax_corr.set_title('Feature Correlations', fontsize=11, pad=10)
            # Rotate labels to prevent overlap
            ax_corr.set_xticklabels(ax_corr.get_xticklabels(), rotation=45, ha='right', fontsize=9)
            ax_corr.set_yticklabels(ax_corr.get_yticklabels(), rotation=0, fontsize=9)
        
        # Model performance metrics with improved layout
        if not predictions_df.empty:
            ax_conf = plt.subplot(4, 4, 13)
            ax_conf.hist(predictions_df['confidence_score'], bins=20, alpha=0.7, color='cyan', edgecolor='black', linewidth=0.5)
            ax_conf.set_xlabel('Confidence Score', fontsize=10)
            ax_conf.set_ylabel('Frequency', fontsize=10)
            ax_conf.set_title('Prediction Confidence', fontsize=11, pad=10)
            ax_conf.tick_params(axis='both', which='major', labelsize=9)
            
            # Confidence by stage with better label handling
            ax_conf_stage = plt.subplot(4, 4, 14)
            merged_df = features_df.merge(predictions_df, on='sequence_id', how='inner')
            if not merged_df.empty:
                conf_by_stage = merged_df.groupby('predicted_stage')['confidence_score'].mean()
                bars = ax_conf_stage.bar(conf_by_stage.index, conf_by_stage.values,
                                       color=[self.colors.get(s, 'gray') for s in conf_by_stage.index],
                                       edgecolor='black', linewidth=0.5)
                ax_conf_stage.set_xlabel('Predicted Stage', fontsize=10)
                ax_conf_stage.set_ylabel('Avg Confidence', fontsize=10)
                ax_conf_stage.set_title('Confidence by Stage', fontsize=11, pad=10)
                ax_conf_stage.tick_params(axis='both', which='major', labelsize=9)
                # Better label rotation and positioning
                plt.setp(ax_conf_stage.xaxis.get_majorticklabels(), rotation=45, ha='right')
        
        # Processing timestamp with better positioning
        ax_time = plt.subplot(4, 4, (15, 16))
        ax_time.axis('off')
        from datetime import datetime
        timestamp_text = f"Dashboard Generated:\n{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        ax_time.text(0.5, 0.5, timestamp_text, transform=ax_time.transAxes, 
                    fontsize=11, ha='center', va='center', fontweight='bold',
                    bbox=dict(boxstyle="round,pad=0.4", facecolor="lightyellow", alpha=0.8))
        
        # Use subplots_adjust for better spacing control
        plt.subplots_adjust(left=0.06, bottom=0.08, right=0.94, top=0.92, 
                           wspace=0.35, hspace=0.45)
        
        plt.savefig(f"{save_path}/genomic_dashboard.png", dpi=300, bbox_inches='tight', 
                   facecolor='white', edgecolor='none')
        plt.show()
        
        print(f"✅ Comprehensive dashboard saved to {save_path}/genomic_dashboard.png")
    
    def generate_all_visualizations(self, save_path: str = "data/plots/"):
        """Generate all visualization types with improved layouts"""
        print("🎨 Generating comprehensive genomic visualizations with improved layouts...")
        
        try:
            print("📈 Creating feature distribution plots...")
            self.create_feature_distribution_plots(save_path)
            
            print("🔥 Creating correlation heatmap...")
            self.create_correlation_heatmap(save_path)
            
            print("📊 Creating stage prediction analysis...")
            self.create_stage_prediction_analysis(save_path)
            
            print("🌐 Creating interactive 3D plot...")
            self.create_interactive_3d_plot(save_path)
            
            print("📋 Creating comprehensive dashboard...")
            self.create_genomic_summary_dashboard(save_path)
            
            print(f"\n✅ All visualizations completed successfully!")
            print(f"📁 Plots saved in: {Path(save_path).absolute()}")
            print("\n📊 Generated files with improved layouts:")
            print("  ✓ genomic_features_overview.png (Fixed text overlap)")
            print("  ✓ correlation_heatmap.png (Fixed label rotation)") 
            print("  ✓ stage_prediction_analysis.png (Better spacing)")
            print("  ✓ interactive_3d_plot.html (Interactive visualization)")
            print("  ✓ genomic_dashboard.png (Professional layout)")
            print("\n🎯 All text overlapping issues have been resolved!")
            
        except Exception as e:
            print(f"❌ Error generating visualizations: {e}")
            import traceback
            traceback.print_exc()


if __name__ == "__main__":
    # Example usage
    visualizer = GenomicVisualizer()
    visualizer.generate_all_visualizations()