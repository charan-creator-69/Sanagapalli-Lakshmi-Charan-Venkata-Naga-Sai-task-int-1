# Customer Churn Prediction

A beginner-friendly machine learning project predicting subscription cancellation using customer demographics, service subscriptions, tenure and billing data.

## Dataset

- Primary source: [IBM Telco Customer Churn sample](https://github.com/IBM/telco-customer-churn-on-icp4d/blob/master/data/Telco-Customer-Churn.csv), a fictional telecommunications company with 7,043 customer records. Review the upstream terms before redistributing it.
- Included `data/demo_churn.csv` is **synthetic** and was generated with random seed 42. It contains 1,500 distinct fictional customers plus five duplicate rows for cleaning practice. Its results are not IBM or real-world results.
- The IBM CSV could not be fetched during project creation. The notebook automatically prefers `data/Telco-Customer-Churn.csv` if available; otherwise it uses the demo. Service subscriptions and tenure are proxies for engagement rather than measured activity logs.

## Setup and execution

Use Python 3.10 or later. Open this directory in Cursor, VS Code or a terminal.

```bash
pip install -r requirements.txt
python download_data.py
jupyter notebook
```

If the download fails, open the dataset source above, choose **Download raw file**, and save it in `data/Telco-Customer-Churn.csv`. Open `customer_churn_prediction.ipynb` and choose Restart Kernel and Run All Cells. Save the notebook. Outputs are stored separately in `outputs/demo/` or `outputs/ibm/`. To run without a browser:

```bash
jupyter nbconvert --to notebook --execute --inplace customer_churn_prediction.ipynb
```

## Method

1. Validate numeric fields, missing values, duplicates and outliers. Drop invalid labels and inconsistent customer duplicates. Keep valid extreme values. Exclude customer identifiers.
2. Engineer active service count, tenure band, and historical average monthly charge.
3. Stratified 80/20 train/test split (seed 42); EDA on training only.
4. Fit median/mode imputation, scaling and one-hot encoding inside each cross-validation fold.
5. Compare Logistic Regression, Decision Tree, Random Forest and a dummy baseline using stratified five-fold cross-validation. Select the strongest non-baseline model by mean validation ROC-AUC.
6. Evaluate once on held-out data using accuracy, precision, recall, F1, ROC-AUC and average precision, at a fixed threshold of 0.5.
7. Compute permutation feature importance and summarize actionable hypotheses and limitations.

## Executed demonstration results (synthetic only)

| Metric | Value |
|---|---:|
| Cleaned rows | 1,500 |
| Training / test | 1,200 / 300 |
| Selected model | Logistic Regression |
| Five-fold mean ROC-AUC | 0.7542 |
| Held-out ROC-AUC | 0.7071 |
| Accuracy | 73.33% |
| Precision | 51.85% |
| Recall | 34.15% |
| F1 | 0.4118 |
| Average precision | 0.4757 |

The synthetic training sample shows the highest churn rate among month-to-month contracts (34.4%). Tenure is the highest-ranked permutation feature. The low recall indicates that many churners are missed at the default threshold; a future validation-only threshold study could improve recall at a cost to precision. These are observations about generated data, not evidence about IBM customers.

## Outputs

Nine PNG figures: class distribution, contract churn, tenure distribution, monthly charges, cross-validation comparison, confusion matrix, ROC curve, precision-recall curve and permutation importance. CSV/JSON files include cleaning log, model comparison, classification report, feature importance, anonymous test scores and metrics. `insights.txt` contains a summary. `model.joblib` stores the fitted preprocessing/classifier pipeline and expects the engineered columns in the notebook. Refit with your installed scikit-learn version before loading a model; never load untrusted joblib files.

## Limitations

Churn associations are not causal. The public IBM sample is fictional and not a longitudinal production dataset. Scores are not necessarily calibrated. The holdout is a random split, not a future-time test. Before real deployment, validate on future customers and check subgroup errors, privacy, and appropriate business thresholds. Avoid discriminatory or punitive use; retention offers should be voluntary.

## Submission

Run all cells with IBM data, verify outputs in `outputs/ibm/`, update this README with the actual measured results and insights, and save the notebook. Keep the original demo results clearly labeled. Create a public GitHub repository called `customer-churn-prediction`; upload code, charts and README, not private customer data. The raw IBM CSV and model weights are ignored by Git by default.

```bash
git init
git add .
git commit -m "Customer Churn Prediction"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/customer-churn-prediction.git
git push -u origin main
```

## References

- [Scikit-learn pipelines](https://scikit-learn.org/stable/modules/compose.html)
- [Cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html)
- [Classification metrics](https://scikit-learn.org/stable/modules/model_evaluation.html)
