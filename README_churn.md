# Assignment 8: Customer Churn Prediction - Model Optimization

**Participant Name:** FATHIMA FILDHA
**MUID:** fathimafildha@mulearn

## Summary
This project revisits the Customer Churn Prediction problem with a focus on **model optimization**. A Logistic Regression baseline is built first, then optimized using a hyperparameter-tuned Random Forest, and the two are rigorously compared. The analysis also identifies the strongest churn drivers to inform retention strategy.

## Dataset
**Source:** https://www.kaggle.com/datasets/muhammadshahidazeem/customer-churn-dataset
Two files: `customer_churn_dataset-training-master.csv` (440,833 rows) and `customer_churn_dataset-testing-master.csv` (64,374 rows). 12 columns: CustomerID, Age, Gender, Tenure, Usage Frequency, Support Calls, Payment Delay, Subscription Type, Contract Length, Total Spend, Last Interaction, Churn.

## Approach
1. **Data cleaning:** Dropped 1 fully-blank row from the training set (test set had 0 missing values). Dropped `CustomerID` as a non-predictive identifier.
2. **EDA & distribution check:** Compared train vs. test distributions before modeling — found they differ meaningfully (see Key Findings below).
3. **Preprocessing:** Label-encoded `Gender`, `Subscription Type`, and `Contract Length` (fit on train, applied to test). Scaled features with `StandardScaler` for the linear model.
4. **Baseline model:** Logistic Regression with default-ish parameters (`max_iter=1000`).
5. **Optimization:** Random Forest tuned via `RandomizedSearchCV` (10 iterations, 3-fold CV, optimizing ROC-AUC) over `n_estimators`, `max_depth`, `min_samples_split`, `min_samples_leaf`, `max_features`.
6. **Comparison:** Evaluated both models on the held-out test file, then re-validated fairly using 5-fold cross-validation within the training distribution alone.
7. **Driver analysis:** Extracted feature importances from the optimized Random Forest.

## Results

### Test-Set Performance (Kaggle-provided test file)

| Metric | Baseline (Logistic Regression) | Optimized (Random Forest) |
|---|---|---|
| Accuracy | 0.5866 | 0.5035 |
| Precision | 0.5346 | 0.4882 |
| Recall | 0.9825 | 0.9987 |
| F1 | 0.6925 | 0.6558 |
| ROC-AUC | **0.7754** | 0.5986 |

### Within-Train-Distribution Performance (5-fold CV, fair comparison)

| Model | Mean ROC-AUC (5-fold CV) |
|---|---|
| Logistic Regression | 0.9284 |
| Random Forest (tuned) | **0.9999** |

## Key Findings

1. **Train and test come from different underlying distributions.** `Gender` majority flips (Male 56.8% in train vs. Female 53.4% in test), `Contract Length` differs sharply (Monthly is 19.8% of train but 34.4% of test), and the overall churn rate differs (56.7% train vs. 47.4% test). This was discovered *before* modeling by directly comparing categorical distributions between the two files.

2. **Optimization genuinely worked — when measured fairly.** Within the training distribution (5-fold cross-validation, same distribution for both models), the tuned Random Forest reaches a near-perfect mean ROC-AUC of 0.9999, versus 0.9284 for Logistic Regression. This is the correct apples-to-apples comparison and shows the tuning had a large, real effect.

3. **The provided test file tells a different — and equally important — story.** On that file, the optimized Random Forest actually scores *lower* (ROC-AUC 0.599) than the simple baseline (0.775). This isn't evidence that tuning failed; it's evidence that the Random Forest fit train-specific patterns (tied to the training population's particular demographic mix) that don't hold in the test file's different population, while the simpler Logistic Regression's more constrained decision boundary happened to transfer a bit more gracefully across the shift.

4. **Support Calls is the dominant churn driver** (importance 0.319), well ahead of Total Spend (0.221), Age (0.153), and Payment Delay (0.134). Contract Length (0.083) and Last Interaction (0.044) matter moderately. Gender, Tenure, Usage Frequency, and Subscription Type contribute comparatively little.

## Business Insights & Recommendations
- **Support Calls (top driver):** Treat rising support-call frequency as an early churn warning sign — trigger proactive account review or outreach when a customer's call volume spikes.
- **Total Spend:** Use spend level to prioritize retention effort on high-value at-risk customers rather than treating all churn risk equally.
- **Payment Delay:** Flag accounts with repeated payment delays for a retention check-in before they churn.
- **Contract Length:** Since contract type meaningfully affects churn, incentivize monthly customers toward longer commitments (discounts, loyalty perks) to reduce churn exposure.
- **Data quality:** Before deploying either model, resolve the train/test distribution mismatch — validate that live/production traffic matches the training population, or explicitly test model robustness under distribution shift.

## Conclusions
Model optimization (Random Forest + hyperparameter tuning) produced a substantial, genuine improvement over the Logistic Regression baseline, confirmed by fair cross-validation within a consistent data distribution (ROC-AUC 0.928 → 0.9999). However, evaluating strictly on the Kaggle-provided test file — which was found to come from a different distribution than the training file — showed the optimized model generalizing worse than the baseline there. Both results are reported here because they tell complementary parts of the same story: optimization worked, but its benefits are conditional on train and evaluation data sharing a consistent distribution, a check that's just as important as the model metrics themselves.

## Repository Contents
- `model_optimization.ipynb` — Full baseline, optimization, comparison, and driver-analysis workflow
- `README.md` — This file
- `customer_churn_dataset-training-master.csv` — Training data
- `customer_churn_dataset-testing-master.csv` — Testing data

## How to Run
1. Download both CSV files from the Kaggle link above and place them in the same folder as `model_optimization.ipynb`
2. Run `pip install pandas numpy matplotlib seaborn scikit-learn` if not already installed
3. Open `model_optimization.ipynb` in Jupyter and run all cells
