# 🚗 Used Car Price Prediction – EDA, Data Cleaning & Feature Engineering

## 📌 Project Overview

This project performs **Exploratory Data Analysis (EDA), Data Cleaning, and Feature Engineering** on the **Used Car Price Prediction Dataset**. The objective is to prepare the dataset for machine learning by improving data quality, handling missing values, engineering meaningful features, and exporting a cleaned dataset.

---

## 📂 Dataset

- **Dataset:** Used Car Price Prediction Dataset
- **Source:** https://www.kaggle.com/datasets/taeefnajib/used-car-price-prediction-dataset

The dataset contains **4,009 used car listings** with **12 features**:

- brand
- model
- model_year
- milage
- fuel_type
- engine
- transmission
- ext_col
- int_col
- accident
- clean_title
- price

---

# 📊 Exploratory Data Analysis

## Dataset Information

| Metric | Value |
|--------|------:|
| Total Records | **4009** |
| Total Features | **12** |
| Numerical Features | **1** |
| Categorical Features | **11** |

### Numerical Feature

- **model_year**

### Categorical Features

- brand
- model
- milage
- fuel_type
- engine
- transmission
- ext_col
- int_col
- accident
- clean_title
- price

---

## Missing Values

| Column | Missing Count | Missing Percentage |
|---------|--------------:|-------------------:|
| clean_title | **596** | **14.87%** |
| fuel_type | **170** | **4.24%** |
| accident | **113** | **2.82%** |

All other columns contain **no missing values**.

---

## Duplicate Records

- Duplicate rows found: **0**

---

## Unique Categories

| Feature | Unique Values |
|---------|--------------:|
| brand | **57** |
| model | **1898** |
| milage | **2818** |
| fuel_type | **7** |
| engine | **1146** |
| transmission | **62** |
| ext_col | **319** |
| int_col | **156** |
| accident | **2** |
| clean_title | **1** |
| price | **1569** |

---

## Price & Mileage Statistics

After converting **price** and **milage** into numeric values:

### Price

- Count: **4009**
- Mean: **44,553.19**
- Standard Deviation: **78,710.64**
- Minimum: **2,000**
- 25% Quartile: **17,200**
- Median: **31,000**
- 75% Quartile: **49,990**
- Maximum: **2,954,083**

### Mileage

- Count: **4009**
- Mean: **64,717.55**
- Standard Deviation: **52,296.60**
- Minimum: **100**
- 25% Quartile: **23,044**
- Median: **52,775**
- 75% Quartile: **94,100**
- Maximum: **405,000**

---

## Outlier Analysis

Price outliers were detected using the **Interquartile Range (IQR)** method.

- Lower Bound: **-31,985**
- Upper Bound: **99,175**
- Price Outliers: **244 vehicles**

Instead of removing these observations, price values were capped at the upper bound to preserve valuable data.

---

# 🛠 Data Cleaning

The following preprocessing steps were performed:

- Converted **price** from text to numeric.
- Converted **milage** from text to numeric.
- Filled missing categorical values with **"Unknown"**.
- Filled missing numerical values using the **median**.
- Removed duplicate rows.
- Converted **model_year** to integer.
- Capped extreme price values using the IQR method.

After cleaning:

- Remaining missing values: **0**
- Duplicate rows removed: **0**

---

# ⚙ Feature Engineering

Five new features were created:

| Feature | Description |
|----------|-------------|
| car_age | Current year − model year |
| mileage_per_year | Mileage divided by vehicle age |
| had_accident_flag | Binary accident indicator |
| is_clean_title | Binary clean title indicator |
| brand_tier | Luxury or Standard brand classification |

Final dataset size:

- **Rows:** 4009
- **Columns:** 17

---

# 📈 Key Insights

1. The dataset originally stored **price** and **milage** as text, requiring conversion before numerical analysis.

2. The dataset contains **57 brands** and **1,898 models**, indicating high-cardinality categorical features.

3. **clean_title** has the highest missing percentage (**14.87%**), followed by **fuel_type (4.24%)** and **accident (2.82%)**.

4. The average used car price is **44,553.19**, while the median price is **31,000**, showing that the price distribution is positively skewed.

5. Using the IQR method, **244 price outliers** were identified. Instead of removing them, their values were capped to reduce the influence of extreme prices.

---

# 📁 Repository Structure

```
Used-Car-Price-Prediction/
│
├── task-3.ipynb
├── cleaned_used_cars.csv
├── README.md
└── dataset.csv
```

---

# 📦 Requirements

```bash
pip install pandas numpy matplotlib
```

---

# ▶ How to Run

1. Clone the repository.
2. Install the required libraries.
3. Open **task-3.ipynb** in Jupyter Notebook.
4. Run all notebook cells.
5. The cleaned dataset will be saved as **cleaned_used_cars.csv**.

---

# 📄 Output

The project generates:

- Exploratory Data Analysis
- Cleaned dataset
- Five engineered features
- **cleaned_used_cars.csv** containing **17 columns** ready for machine learning.

---

## Author

**Fathima Fildha**

Assignment 3 – Used Car Price Prediction: EDA, Data Cleaning & Feature Engineering