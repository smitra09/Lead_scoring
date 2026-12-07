#!/usr/bin/env python3
"""
Test script to verify the Streamlit dashboard can load data properly.
Run this before starting the dashboard to diagnose issues.
"""

import sys
import os

print("=" * 70)
print("LEAD SCORING DASHBOARD - DIAGNOSTIC TEST")
print("=" * 70)

# Test 1: Check Python version
print("\n[1/5] Checking Python version...")
print(f"  Python: {sys.version}")
if sys.version_info < (3, 7):
    print("  ⚠️  WARNING: Python 3.7+ is recommended")
else:
    print("  ✓ Python version is compatible")

# Test 2: Check required packages
print("\n[2/5] Checking required packages...")
packages = ['streamlit', 'pandas', 'matplotlib', 'seaborn']
missing_packages = []

for package in packages:
    try:
        __import__(package)
        print(f"  ✓ {package} is installed")
    except ImportError:
        print(f"  ✗ {package} is NOT installed")
        missing_packages.append(package)

if missing_packages:
    print(f"\n  Missing packages: {', '.join(missing_packages)}")
    print("  Install them with:")
    print(f"  pip install {' '.join(missing_packages)}")
    sys.exit(1)

# Test 3: Check if CSV files exist
print("\n[3/5] Checking input CSV files...")
current_dir = os.path.dirname(os.path.abspath(__file__))
files_to_check = [
    'lead_scoring_summary.csv',
    'lead_scores_0_100.csv'
]

for file in files_to_check:
    file_path = os.path.join(current_dir, file)
    if os.path.exists(file_path):
        size = os.path.getsize(file_path)
        print(f"  ✓ {file} found ({size:,} bytes)")
    else:
        print(f"  ✗ {file} NOT found")
        sys.exit(1)

# Test 4: Load and validate data
print("\n[4/5] Loading and validating data...")
try:
    import pandas as pd
    
    summary_df = pd.read_csv(os.path.join(current_dir, 'lead_scoring_summary.csv'))
    print(f"  ✓ lead_scoring_summary.csv loaded ({len(summary_df)} rows)")
    
    scores_df = pd.read_csv(os.path.join(current_dir, 'lead_scores_0_100.csv'))
    print(f"  ✓ lead_scores_0_100.csv loaded ({len(scores_df)} rows)")
    
    # Verify required columns
    required_cols = ['Lead_ID', 'Lead_Score', 'Tier', 'Segment', 'Actual_Conversion']
    missing_cols = [col for col in required_cols if col not in scores_df.columns]
    
    if missing_cols:
        print(f"  ⚠️  Missing columns: {missing_cols}")
    else:
        print(f"  ✓ All required columns present")
    
except Exception as e:
    print(f"  ✗ Error loading data: {e}")
    sys.exit(1)

# Test 5: Check streamlit app syntax
print("\n[5/5] Checking streamlit app syntax...")
app_file = os.path.join(current_dir, 'streamlit_app.py')
try:
    with open(app_file, 'r') as f:
        compile(f.read(), app_file, 'exec')
    print(f"  ✓ streamlit_app.py has valid Python syntax")
except SyntaxError as e:
    print(f"  ✗ Syntax error in streamlit_app.py: {e}")
    sys.exit(1)

print("\n" + "=" * 70)
print("✓ ALL TESTS PASSED!")
print("=" * 70)
print("\nYou can now start the dashboard with:")
print("  streamlit run streamlit_app.py")
print("\nThe dashboard will open at: http://localhost:8501")
print("=" * 70)
