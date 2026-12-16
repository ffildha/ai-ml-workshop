# Car Price Prediction — CarDekho Used Car Dataset

Epochs '26 · Assignment 5 — Regression Models

## Business Objective
Predict the selling price of used cars listed on CarDekho, using details like age, mileage, engine size, fuel type, and brand. This helps sellers set a fair price and helps buyers know if a listing is priced reasonably.

## Dataset
- Source: [CarDekho Used Car Dataset](https://www.kaggle.com/datasets/manishkr1754/cardekho-used-car-data) (Kaggle)
- 15,411 rows, 13 columns
- After removing duplicates: 15,244 rows

## Target Variable
- `selling_price`

## Features
**Numerical:** `vehicle_age`, `km_driven`, `mileage`, `engine`, `max_power`, `seats`

**Categorical:** `brand`, `seller_type`, `fuel_type`, `transmission_type`

`car_name` and `model` were dropped (too many unique values).

## Preprocessing
- Checked for missing values (none found)
- Removed 167 duplicate rows
- Dropped `car_name` and `model`
- One-hot encoded categorical columns
- Train/test split: 80/20
- Applied `StandardScaler` (only used for Linear Regression)

## Models Used
1. Linear Regression
2. Decision Tree Regressor
3. Random Forest Regressor

## Results

| Model | MAE | MSE | RMSE | R² Score |
|---|---|---|---|---|
| Random Forest Regressor | 101,422.85 | 8.07e10 | 284,064.65 | 0.867 |
| Decision Tree Regressor | 120,685.77 | 1.01e11 | 317,265.04 | 0.834 |
| Linear Regression | 197,967.54 | 1.60e11 | 400,205.96 | 0.737 |

## Best Model
**Random Forest Regressor** — lowest error, highest R². It handles non-linear relationships better than Linear Regression and reduces overfitting compared to a single Decision Tree.

## Key Observations
- Linear Regression performed worst — car prices don't follow a straight-line pattern.
- Random Forest improved on the Decision Tree by averaging multiple trees.
- 464 rows had unusually high `km_driven` values.



## How to Run
1. Download `cardekho_dataset.csv` from Kaggle
2. Place it in a `data/` folder
3. Open `car_price_prediction.ipynb` and run all cells