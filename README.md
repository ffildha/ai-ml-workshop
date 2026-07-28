# Car Price Prediction — CarDekho Used Car Dataset

Epochs '26 · Assignment 5 — Regression Models

## Business Objective
CarDekho is one of India's biggest platforms for buying and selling used cars. One of the hardest parts of listing a used car is figuring out what it's actually worth — price it too high and it sits unsold, price it too low and the seller loses money. The goal of this project is to build a model that predicts a used car's selling price based on things like its age, mileage, engine specs, fuel type, and brand, so that both buyers and sellers have a data-backed number to work from instead of guessing.

## Dataset Overview
- **Source**: [CarDekho Used Car Dataset](https://www.kaggle.com/datasets/manishkr1754/cardekho-used-car-data) on Kaggle
- 15,411 used car listings with details like brand, model, age, kilometers driven, fuel type, transmission, mileage, engine size, power, seats, and the final selling price.
- After removing 167 duplicate rows, the working dataset had 15,244 rows.

## Features & Target Variable

**Target**
- `selling_price` — what the car actually sold/listed for. This is a continuous value, so it's a regression problem, not classification.

**Numerical features**: `vehicle_age`, `km_driven`, `mileage`, `engine`, `max_power`, `seats`

**Categorical features**: `brand`, `seller_type`, `fuel_type`, `transmission_type`

I dropped `car_name` and `model` — both had way too many unique values (120+ distinct models) to one-hot encode without blowing up the feature space and risking overfitting, especially for a first pass at this.

## Preprocessing Summary
- Checked for missing values — there weren't any in this dataset, but I still added median/mode imputation logic in case that changes with a different data pull.
- Dropped 167 duplicate rows.
- Dropped `car_name` and `model` for the cardinality reason above.
- One-hot encoded the remaining categorical columns (`brand`, `seller_type`, `fuel_type`, `transmission_type`) since none of them have a natural order.
- Split into train/test (80/20) **before** scaling, so the scaler only ever sees training data — otherwise you'd leak information from the test set into your preprocessing.
- Scaled features with `StandardScaler`, but only used the scaled version for Linear Regression. Tree-based models split on raw thresholds, so scaling doesn't do anything for them.

## Regression Models Implemented
1. Linear Regression
2. Decision Tree Regressor
3. Random Forest Regressor

## Performance Comparison

Tested on the held-out 20% split (3,049 rows):

| Model | MAE | MSE | RMSE | R² Score |
|---|---|---|---|---|
| **Random Forest Regressor** | **101,422.85** | **8.07 × 10¹⁰** | **284,064.65** | **0.867** |
| Decision Tree Regressor | 120,685.77 | 1.01 × 10¹¹ | 317,265.04 | 0.834 |
| Linear Regression | 197,967.54 | 1.60 × 10¹¹ | 400,205.96 | 0.737 |

## Best-Performing Model
Random Forest came out on top by a decent margin — R² of 0.867 vs. 0.834 for the Decision Tree and 0.737 for Linear Regression. The MAE gap is the more intuitive number here: Random Forest is off by about ₹101k on average, while Linear Regression is off by almost ₹198k — nearly double. That gap makes sense once you think about how car prices actually work: depreciation isn't a straight line, and things like brand and fuel type interact with age and mileage in ways a linear model just can't represent. The Random Forest also edges out the single Decision Tree because it's averaging over 200 trees, which smooths out the overfitting that one tree on its own tends to do.

## Key Observations
- The jump from Linear Regression to the tree-based models is the biggest single takeaway — car pricing here is clearly non-linear.
- The single Decision Tree already does reasonably well (R² = 0.834), which shows most of the signal is captured with just non-linear splits — the ensembling in Random Forest is what closes the rest of the gap.
- 464 rows had `km_driven` values outside the IQR-based outlier bounds, which is worth investigating further (see improvements below).
- Feature scaling only mattered for Linear Regression, as expected.

## Future Improvements
1. Tune hyperparameters properly with `GridSearchCV` or `RandomizedSearchCV` instead of the fixed `max_depth`/`n_estimators` values used here.
2. Try gradient boosting (XGBoost or LightGBM) — these usually beat Random Forest on tabular data like this.
3. Use k-fold cross-validation instead of a single train/test split, since a single split can be a bit noisy depending on which rows land in the test set.
4. Add more engineered features — e.g. a power-to-engine ratio, or encoding brand by its average selling price instead of one-hot.
5. Look closer at the 464 `km_driven` outliers and the extreme `selling_price` values — some of these might be data entry errors worth cleaning up rather than leaving in.

## How to Run
1. Download `cardekho_dataset.csv` from the Kaggle link above.
2. Place it inside a `data/` folder in the project directory.
3. Open `car_price_prediction.ipynb` and run all cells in order (Kernel → Restart & Run All).