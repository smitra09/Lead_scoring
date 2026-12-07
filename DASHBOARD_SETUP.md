# Lead Scoring Dashboard - Setup & Testing Guide

## Quick Start

### Step 1: Install Dependencies
Open your terminal and run:

```bash
cd "/Users/sanjanamitra/Documents/Artificial Intelligence (AI)/Code/Lead_scoring"
pip install -r requirements.txt
```

### Step 2: Run Diagnostic Test
Before starting the dashboard, verify everything is set up correctly:

```bash
python test_dashboard.py
```

**Expected Output:**
```
==============================================================================
LEAD SCORING DASHBOARD - DIAGNOSTIC TEST
==============================================================================

[1/5] Checking Python version...
  Python: 3.x.x ...
  ✓ Python version is compatible

[2/5] Checking required packages...
  ✓ streamlit is installed
  ✓ pandas is installed
  ✓ matplotlib is installed
  ✓ seaborn is installed

[3/5] Checking input CSV files...
  ✓ lead_scoring_summary.csv found (XXX bytes)
  ✓ lead_scores_0_100.csv found (XXX bytes)

[4/5] Loading and validating data...
  ✓ lead_scoring_summary.csv loaded (XX rows)
  ✓ lead_scores_0_100.csv loaded (XXXX rows)
  ✓ All required columns present

[5/5] Checking streamlit app syntax...
  ✓ streamlit_app.py has valid Python syntax

==============================================================================
✓ ALL TESTS PASSED!
==============================================================================
```

If all tests pass, proceed to Step 3.

### Step 3: Start the Dashboard
```bash
streamlit run streamlit_app.py
```

**Expected Output:**
```
  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.1.2:8501
```

### Step 4: Open in Browser
Copy and paste one of these URLs into your browser:
- **Local URL:** `http://localhost:8501` (recommended)
- **Network URL:** `http://192.168.1.2:8501` (access from other devices)

---

## Testing the Dashboard

### Visual Tests
Once the dashboard opens, verify the following:

#### 1. **Overview Tab** ✓
- [ ] Title "📊 Lead Scoring Dashboard" is displayed
- [ ] 4 metric cards show: Total Leads, Average Score, Median Score, Max Score
- [ ] Summary table displays key statistics (Total Leads, Average Score, etc.)

#### 2. **Lead Analysis Tab** ✓
- [ ] Score Distribution histogram appears
- [ ] Conversion Rate by Tier bar chart is visible
- [ ] Lead Score vs Conversion Probability scatter plot displays
- [ ] Segment distribution pie chart is shown

#### 3. **Segments & Tiers Tab** ✓
- [ ] Leads by Tier horizontal bar chart displays
- [ ] Leads by Segment bar chart shows all segments
- [ ] Tier & Segment details table appears at bottom

#### 4. **Detailed Search Tab** ✓
- [ ] Tier filter dropdown works (multiselect)
- [ ] Segment filter dropdown works (multiselect)
- [ ] Lead Score Range slider appears and is adjustable
- [ ] Conversion Status radio buttons work
- [ ] Sort dropdown selects different columns
- [ ] Results table displays filtered data
- [ ] Download button allows CSV export

### Interactive Tests
1. **Filter Testing:**
   - Select different tiers → Results table updates
   - Select different segments → Results table updates
   - Adjust score slider → Range changes in table

2. **Data Export:**
   - Click "Download Filtered Data" button
   - Verify CSV file downloads correctly
   - Open CSV in spreadsheet to confirm data

3. **Navigation:**
   - Click each tab in sidebar
   - Verify all content loads correctly
   - Check that all visualizations render

---

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'pandas'"
**Solution:** Install requirements
```bash
pip install -r requirements.txt
```

### Issue: "FileNotFoundError: lead_scoring_summary.csv"
**Solution:** Verify you're in the correct directory
```bash
cd "/Users/sanjanamitra/Documents/Artificial Intelligence (AI)/Code/Lead_scoring"
pwd  # Should show the correct path
ls *.csv  # Should list the CSV files
```

### Issue: Dashboard loads but is blank or missing data
**Solution:** Run the diagnostic test
```bash
python test_dashboard.py
```

### Issue: "Address already in use" (port 8501 in use)
**Solution:** Kill the existing streamlit process and restart
```bash
# Find process on port 8501
lsof -i :8501

# Kill the process (replace XXXX with PID)
kill -9 XXXX

# Start fresh
streamlit run streamlit_app.py
```

### Issue: Slow performance
**Solution:** The app caches data after first load. Clear cache:
- Restart streamlit: Press `Ctrl+C` in terminal and run `streamlit run streamlit_app.py` again
- Or click "⟲ Rerun" button in browser

---

## Features Overview

### 📊 Overview Tab
- Displays key metrics at a glance
- Shows summary statistics table
- Total lead counts and score distributions

### 📈 Lead Analysis Tab
- Score distribution histogram
- Conversion rate analysis by tier
- Scatter plot of score vs conversion probability
- Pie chart showing segment distribution

### 🎯 Segments & Tiers Tab
- Bar charts for tier and segment breakdowns
- Detailed table with conversion metrics
- Average scores by tier/segment combination

### 🔍 Detailed Search Tab
- Multi-select filters for Tier and Segment
- Adjustable lead score range slider
- Filter by conversion status
- Sort by any column
- Download filtered results as CSV

---

## System Requirements
- Python 3.7+
- Recent browser (Chrome, Firefox, Safari, Edge)
- macOS, Linux, or Windows
- ~50MB disk space for requirements

## File Structure
```
Lead_scoring/
├── streamlit_app.py           # Main dashboard application
├── test_dashboard.py          # Diagnostic testing script
├── requirements.txt           # Python dependencies
├── lead_scoring_summary.csv   # Summary metrics data
├── lead_scores_0_100.csv      # Individual lead scores
└── .streamlit/config.toml     # Streamlit configuration
```
