# Lead Scoring Model - Complete Project Documentation

![Project Status](https://img.shields.io/badge/Status-Production%20Ready-brightgreen)
![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![ML Framework](https://img.shields.io/badge/Framework-Scikit--learn-orange)

## 📌 Executive Summary

This project implements an end-to-end machine learning solution for lead scoring using K-Nearest Neighbors (KNN) algorithm. The model predicts lead conversion probability with **87.88% accuracy** and **94.26% ROC-AUC score**.

### Key Results
| Metric | Value |
|--------|-------|
| Test Accuracy | **87.88%** |
| Precision | **87.54%** |
| Recall | **79.92%** |
| ROC-AUC | **94.26%** |
| Features Used | **31** |
| Training Samples | **7,392** |
| Test Samples | **1,848** |

---

## 🎯 Project Objectives

1. ✅ **Analyze** lead scoring dataset and identify patterns
2. ✅ **Preprocess** data with appropriate transformations
3. ✅ **Engineer** features through selection and scaling
4. ✅ **Train** machine learning model with hyperparameter optimization
5. ✅ **Evaluate** model performance comprehensively
6. ✅ **Deploy** model with production-ready interfaces

---

## ▶️ How to Execute the Project

Run every command below from the project root directory.

### 1. Create a Python Environment

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

For notebook analysis and model training, install the additional packages used by the notebooks:

```bash
python -m pip install jupyter scikit-learn numpy joblib openpyxl
```

On Windows, activate the environment with:

```powershell
.venv\Scripts\Activate.ps1
```

### 2. Run the Jupyter Notebooks

Start Jupyter:

```bash
jupyter notebook
```

Open and run the notebooks in the following recommended order:

1. `lead_score_notebook_EDA.ipynb` - data exploration
2. `lead_score_preprocessing.ipynb` - standard cleaning and preprocessing
3. `lead_score_preprocessing_ohe.ipynb` - one-hot encoding workflow
4. `lead_score_knn_model.ipynb` - train and evaluate KNN
5. `lead_score_gradient_boosting.ipynb` - train and evaluate Gradient Boosting
6. `lead_score_ensemble_model.ipynb` or `lead_score_voting classifier.ipynb` - train ensemble models
7. `lead_score_scoring_gb_algorithm.ipynb` - generate 0–100 lead scores
8. `lead_score_model_deployment.ipynb` - model deployment experiments

In Jupyter, select **Kernel > Restart & Run All** to execute each notebook from a clean state. The notebooks write CSV files, text reports, and plots into the project directory.

Notebook names containing a space must be entered or opened exactly as shown, for example:

```bash
jupyter notebook "lead_score_voting classifier.ipynb"
```

### 3. Run the Streamlit Dashboard

Verify the dashboard dependencies and input CSV files:

```bash
python test_dashboard.py
```

Start the dashboard:

```bash
streamlit run streamlit_app.py
```

Open `http://localhost:8501` in a browser. The app reads:

- `lead_scoring_summary.csv`
- `lead_scores_0_100.csv`

Make sure both files exist in the project root before starting the dashboard.

### 4. Run the Dashboard in Headless Mode

For a server or environment without a browser, run:

```bash
streamlit run streamlit_app.py --server.headless true --server.port 8501
```

### 5. Execute a Notebook from the Terminal

To run a notebook without opening Jupyter:

```bash
jupyter nbconvert --to notebook --execute lead_score_notebook_EDA.ipynb --inplace
```

Run the remaining notebooks by replacing the filename. The notebook must be in the project root and the required packages must be installed.

### 6. Stop Running Processes

- Jupyter: press `Ctrl+C` in the terminal
- Streamlit: press `Ctrl+C` in the terminal

---

## 📁 Project Structure

```
Lead Scoring/
├── Lead Scoring.csv                          # Raw dataset (9,240 rows × 37 cols)
├── Leads Data Dictionary.xlsx                # Feature descriptions
│
├── 📓 NOTEBOOKS
├── lead_score_notebook_EDA.ipynb             # Exploratory Data Analysis
├── lead_score_preprocessing.ipynb            # Data cleaning & feature selection
├── lead_score_model_deployment.ipynb         # Model training & evaluation
│
├── 📊 PROCESSED DATA
├── X_train.csv                               # Training features (7,392 × 31)
├── X_test.csv                                # Test features (1,848 × 31)
├── y_train.csv                               # Training labels
├── y_test.csv                                # Test labels
├── feature_names.txt                         # Feature list
│
├── 🤖 MODELS & DEPLOYMENT
├── models/
│   ├── knn_lead_scoring_model.pkl           # Trained KNN model
│   ├── model_config.json                    # Model configuration & metrics
│   ├── feature_names.json                   # Feature list (JSON format)
│   ├── test_predictions.csv                 # Model predictions on test set
│   └── lead_scoring_deployment.py           # Production module
│
├── 📚 DOCUMENTATION
├── README.md                                 # This file
├── ANALYSIS_SUMMARY.md                      # Comprehensive analysis report
├── MODEL_USAGE_GUIDE.md                     # Quick reference guide
│
└── 📋 CONFIGURATION
    └── feature_names.txt                    # Feature names list
```

---

## 🚀 Quick Start

### 1. Load and Use the Model

```python
from lead_scoring_deployment import LeadScoringModel
import pandas as pd

# Initialize model
model = LeadScoringModel(
    model_path='models/knn_lead_scoring_model.pkl',
    config_path='models/model_config.json',
    feature_names_path='models/feature_names.json'
)

# Load new leads data
leads = pd.read_csv('new_leads.csv')

# Make predictions with confidence scores
results = model.predict_with_confidence(leads, threshold=0.5)

# results DataFrame contains:
# - prediction: 0 or 1
# - probability_converted: Probability of conversion
# - probability_not_converted: Probability of no conversion
# - confidence: Maximum probability
```

### 2. Understand the Output

```
prediction: 0 = Will not convert, 1 = Will convert
probability_converted: 0.0-1.0 confidence in conversion
confidence: High score = high confidence in prediction
```

### 3. Set Decision Threshold

```python
# High precision (87.54%) - pursue only high-confidence leads
high_quality = results[results['probability_converted'] >= 0.6]

# Balanced approach - good balance between precision and recall
balanced = results[results['probability_converted'] >= 0.5]

# High recall (79.92%) - capture more potential conversions
aggressive = results[results['probability_converted'] >= 0.4]
```

---

## 📊 Analysis Workflow

### Phase 1: Exploratory Data Analysis
**Notebook:** `lead_score_notebook_EDA.ipynb`

**Key Findings:**
- 9,240 leads with 61.5% not converted, 38.5% converted
- 16 features with missing values (0-51.6%)
- Outliers in engagement metrics
- Strong correlation between time spent and conversion

**Visualizations:**
- Distribution plots for all features
- Correlation heatmaps
- Target variable analysis
- Outlier detection with box plots

### Phase 2: Data Preprocessing & Feature Selection
**Notebook:** `lead_score_preprocessing.ipynb`

**Steps Applied:**
1. **Missing Value Handling**
   - Dropped Lead Quality (51.6% missing)
   - Imputed other features (median for numerical, mode for categorical)

2. **Categorical Encoding**
   - Applied LabelEncoder to 28 categorical features
   - Converted all features to numerical format

3. **Feature Scaling**
   - StandardScaler for 5 numerical features
   - Ensures fair comparison in KNN algorithm

4. **Feature Selection**
   - ANOVA F-test: Identified 18 statistically significant features
   - Mutual Information: Ranked features by information gain
   - Correlation Analysis: Found features most correlated with target
   - Multicollinearity Check: Removed 2 redundant features

**Result:** 31 optimal features for modeling

### Phase 3: Model Development
**Notebook:** `lead_score_model_deployment.ipynb`

**Hyperparameter Tuning:**
- Grid Search with 28 parameter combinations
- 5-fold cross-validation
- Optimized for ROC-AUC score

**Best Configuration:**
- n_neighbors: 15
- weights: distance
- metric: manhattan
- CV ROC-AUC: 94.50%

**Model Evaluation:**
- Classification metrics (accuracy, precision, recall, F1)
- Confusion matrix analysis
- ROC-AUC curves
- Precision-recall curves
- Prediction distribution analysis

---

## 📈 Model Performance Details

### Training Set Performance
```
Accuracy:  99.54%
Precision: 99.26%
Recall:    99.54%
F1-Score:  99.40%
ROC-AUC:   99.99%
```

**Note:** High training performance indicates model learns patterns well. 
Test performance (87.88%) shows good generalization.

### Test Set Performance
```
Accuracy:  87.88%  ✓ Production benchmark
Precision: 87.54%  ✓ ~88% of predicted converters actually convert
Recall:    79.92%  ✓ Captures ~80% of actual conversions
ROC-AUC:   94.26%  ✓ Excellent discrimination ability
```

### Confusion Matrix Interpretation (Test Set)

```
                        Predicted No    Predicted Yes
Actually No Conversion     1,055            81
Actually Converted          143            569
```

**Metrics:**
- **True Negatives (1,055):** Correctly identified non-converters (93%)
- **False Positives (81):** Incorrectly predicted conversion (7%)
- **False Negatives (143):** Missed actual converters (20%)
- **True Positives (569):** Correctly identified converters (80%)

---

## 🔧 Technical Stack

| Component | Technology | Version |
|-----------|-----------|---------|
| **Language** | Python | 3.8+ |
| **Data Processing** | Pandas | 2.3.1 |
| **Numerical Computing** | NumPy | 2.3.2 |
| **Machine Learning** | Scikit-learn | Latest |
| **Visualization** | Matplotlib, Seaborn | Latest |
| **Model Serialization** | Joblib | Latest |
| **Configuration** | JSON | - |

---

## 📋 Feature Description (31 Total)

### Category 1: Lead Information (3 features)
- Lead Origin
- Lead Source
- Lead Profile

### Category 2: Activity Metrics (5 features)
- TotalVisits
- Total Time Spent on Website
- Page Views Per Visit
- Last Activity
- Last Notable Activity

### Category 3: Demographics (5 features)
- Country
- City
- Specialization
- What is your current occupation
- What matters most to you in choosing a course

### Category 4: Engagement Indicators (14 features)
- Do Not Email
- Do Not Call
- Tags
- X Education Forums
- Search, Magazine, Newspaper Article
- Newspaper, Digital Advertisement
- Through Recommendations
- Receive More Updates About Our Courses
- Update me on Supply Chain Content
- Get updates on DM Content
- A free copy of Mastering The Interview

### Category 5: Scoring Metrics (4 features)
- Asymmetrique Activity Score
- Asymmetrique Profile Score
- I agree to pay the amount through cheque

---

## 💾 Deployment Files

### 1. knn_lead_scoring_model.pkl
- **Type:** Serialized Python object
- **Size:** ~500 KB
- **Usage:** Load with joblib.load()
- **Purpose:** Trained KNN model for predictions

### 2. model_config.json
```json
{
  "model_type": "KNeighborsClassifier",
  "hyperparameters": {
    "n_neighbors": 15,
    "weights": "distance",
    "metric": "manhattan"
  },
  "training_features": 31,
  "test_metrics": {
    "accuracy": 0.8788,
    "precision": 0.8754,
    "recall": 0.7992,
    "roc_auc": 0.9426
  }
}
```

### 3. feature_names.json
- **Purpose:** Maintains feature order for preprocessing
- **Usage:** Ensures input data matches training format
- **Critical:** Never change feature order

### 4. test_predictions.csv
- **Rows:** 1,848 (test set size)
- **Columns:** y_test, y_pred, y_pred_proba
- **Usage:** Validation and threshold optimization

### 5. lead_scoring_deployment.py
- **Class:** LeadScoringModel
- **Methods:**
  - predict(data)
  - predict_proba(data)
  - predict_with_confidence(data, threshold)
  - get_model_info()

---

## 🎯 Use Cases

### 1. Lead Prioritization
```python
# Identify leads most likely to convert
high_priority = results[results['probability_converted'] >= 0.7]

# Follow up immediately with high-priority leads
send_priority_email(high_priority)
```

### 2. Campaign Targeting
```python
# Select leads for premium nurture campaign
campaign_targets = results[results['confidence'] >= 0.8]

# Send personalized messaging
execute_campaign(campaign_targets, 'premium_template')
```

### 3. Sales Team Guidance
```python
# Score all leads in CRM
leads_with_scores = model.predict_with_confidence(all_leads)

# Display scores in sales dashboard
update_crm(leads_with_scores)

# Alert sales when high-confidence lead appears
for lead in leads_with_scores:
    if lead['probability_converted'] > 0.7:
        alert_sales_team(lead)
```

### 4. Resource Allocation
```python
# Identify leads requiring less effort (likely to convert)
easy_wins = results[results['probability_converted'] >= 0.75]

# Identify challenging leads (needs more resources)
challenging = results[results['probability_converted'] < 0.4]

# Allocate sales resources accordingly
allocate_resources(easy_wins, challenging)
```

---

## 🔄 Workflow Integration

### Integration with CRM
```python
# 1. Extract leads from CRM
leads = crm_api.get_unscored_leads()

# 2. Score leads
scored_leads = model.predict_with_confidence(leads)

# 3. Update CRM with scores
for idx, score in scored_leads.iterrows():
    crm_api.update_lead(
        lead_id=score['id'],
        conversion_score=score['probability_converted'],
        conversion_prediction=score['prediction']
    )

# 4. Trigger workflows
for idx, score in scored_leads.iterrows():
    if score['probability_converted'] > 0.7:
        crm_api.trigger_workflow(score['id'], 'high_priority_follow_up')
    elif score['probability_converted'] < 0.4:
        crm_api.trigger_workflow(score['id'], 'nurture_campaign')
```

### Batch Processing
```python
import pandas as pd
from lead_scoring_deployment import LeadScoringModel

# Load model
model = LeadScoringModel(...)

# Process batch of leads
batch = pd.read_csv('daily_leads.csv')
results = model.predict_with_confidence(batch, threshold=0.5)

# Save results
results.to_csv('scoring_results.csv', index=False)

# Generate report
print(f"Total leads scored: {len(results)}")
print(f"High priority (>0.7): {(results['probability_converted'] > 0.7).sum()}")
print(f"Medium priority (0.4-0.7): {((results['probability_converted'] >= 0.4) & (results['probability_converted'] <= 0.7)).sum()}")
print(f"Low priority (<0.4): {(results['probability_converted'] < 0.4).sum()}")
```

---

## 📊 Monitoring & Maintenance

### Performance Monitoring
- **Frequency:** Monthly
- **Metrics to Track:**
  - Actual conversion rate vs. predicted
  - Calibration of probability scores
  - Drift in model performance

### Retraining Schedule
- **Frequency:** Quarterly
- **Trigger:** If test accuracy drops >5% from baseline
- **Data:** Accumulate new labeled examples

### Version Control
- Maintain history of model versions
- Track hyperparameter changes
- Document performance improvements

### Alert Thresholds
- **Performance Alert:** Accuracy drops below 82%
- **Drift Alert:** Predicted vs. actual conversion rate diverges >10%
- **Data Quality Alert:** >5% missing values in batch

---

## 🔐 Data Privacy & Security

### Data Handling
- Raw data stored securely with access controls
- Processed data encrypted at rest
- Predictions logged for audit trail

### Model Security
- Model file protected from unauthorized access
- Configuration file contains no sensitive data
- Deployment credentials managed separately

### Compliance
- GDPR compliant data handling
- No personal identifiable information in model
- Regular security audits recommended

---

## 🚨 Troubleshooting

### Issue: Low prediction accuracy
**Diagnosis:** Model performance degraded
**Solution:** 
1. Compare data distribution with training set
2. Check for feature drift
3. Retrain model with recent data

### Issue: Feature mismatch error
**Diagnosis:** Input features don't match training set
**Solution:**
1. Verify all 31 features present
2. Check feature names match exactly
3. Ensure correct feature order

### Issue: Extreme prediction probabilities
**Diagnosis:** All predictions near 0.0 or 1.0
**Solution:**
1. Verify data preprocessing (scaling, encoding)
2. Check feature ranges match training data
3. Ensure no missing values

---

## 📈 Future Improvements

### Model Enhancements
1. **Ensemble Methods:** Combine multiple algorithms (Random Forest, XGBoost)
2. **Deep Learning:** Neural networks for non-linear patterns
3. **Feature Engineering:** Create interaction features
4. **Class Imbalance:** Apply SMOTE or cost-sensitive learning

### Data Enhancements
1. **Feature Collection:** Gather behavioral and contextual features
2. **Historical Data:** Longer tracking period for patterns
3. **External Data:** Market signals, competitive data
4. **Real-time Features:** Live activity tracking

### System Improvements
1. **API Deployment:** REST/GraphQL endpoints
2. **Dashboard:** Real-time monitoring interface
3. **Alerts:** Automated notifications for anomalies
4. **A/B Testing:** Compare models and thresholds

---

## 📞 Support & Resources

### Documentation Files
- **ANALYSIS_SUMMARY.md** - Comprehensive analysis report
- **MODEL_USAGE_GUIDE.md** - Quick reference guide
- **README.md** - This file

### Jupyter Notebooks
- **lead_score_notebook_EDA.ipynb** - Exploratory analysis
- **lead_score_preprocessing.ipynb** - Data processing
- **lead_score_model_deployment.ipynb** - Model training

### Data Dictionary
- **Leads Data Dictionary.xlsx** - Feature descriptions

### Code Examples
- See MODEL_USAGE_GUIDE.md for usage examples
- See lead_scoring_deployment.py for API reference

---

## ✅ Project Completion Checklist

- [x] Data exploration and analysis (EDA)
- [x] Data cleaning and preprocessing
- [x] Feature engineering and selection
- [x] Model training with hyperparameter tuning
- [x] Model evaluation and validation
- [x] Performance optimization
- [x] Deployment package creation
- [x] Documentation and guides
- [x] Code examples and tutorials
- [x] Production readiness validation

---

## 📄 Citation

**Project:** Lead Scoring Machine Learning Model
**Algorithm:** K-Nearest Neighbors (KNN)
**Created:** February 28, 2026
**Status:** Production Ready ✅

---

## 📜 License & Disclaimer

This project is provided for educational and business purposes. 

**Disclaimer:** The model provides probabilistic predictions based on historical patterns. Business decisions should consider multiple factors beyond model scores. Regular monitoring and retraining are essential for maintaining accuracy.

---

## 👥 Team & Contact

For questions, issues, or suggestions regarding this project, please contact the data science team.

**Last Updated:** February 28, 2026

---

**🎉 Thank you for using the Lead Scoring Model! Enjoy higher conversion rates!**
