#!/usr/bin/env python3
"""
Quick status check for the genomic database
"""

from sequence_db import GenomicDB
from visualizer import GenomicVisualizer
import os

def check_status():
    print("🔍 CHECKING PROJECT STATUS")
    print("=" * 40)
    
    # Check database
    try:
        db = GenomicDB()
        summary = db.get_summary_stats()
        print(f"📊 Database Status:")
        print(f"   Total sequences: {summary['sequences_count']}")
        
        if summary['sequences_count'] > 0:
            print("✅ Data successfully processed!")
            
            # Check for plots directory
            if os.path.exists('plots'):
                plot_files = [f for f in os.listdir('plots') if f.endswith(('.png', '.jpg', '.html'))]
                print(f"📈 Visualizations: {len(plot_files)} files in plots/")
                if plot_files:
                    print("   Files:", ", ".join(plot_files[:3]))
            
            # Quick visualization test
            print("\n🎨 Testing visualization generation...")
            os.makedirs('plots', exist_ok=True)
            
            viz = GenomicVisualizer()
            viz.create_feature_distribution_plots(save_path='plots/')
            print("✅ Basic visualizations created!")
            
            return True
        else:
            print("ℹ️  Database is empty - need to process data")
            return False
            
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    success = check_status()
    
    if success:
        print(f"\n🎉 PROJECT STATUS: READY!")
        print(f"\n🚀 What you can do now:")
        print(f"   1. Run 'python run.py' for interactive analysis")
        print(f"   2. Open my_bio_project.ipynb for detailed analysis")  
        print(f"   3. Check plots/ folder for visualizations")
    else:
        print(f"\n⚠️  Need to process chimpanzee data first")
        print(f"   Run: python process_chimpanzee.py")