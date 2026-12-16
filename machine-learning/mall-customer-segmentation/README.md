# Assignment 7: Mall Customer Segmentation - K-Means Clustering & PCA

**Participant Name:** FATHIMA FILDHA
**MUID:** fathimafildha@mulearn

## Summary
This project segments mall customers into meaningful groups using K-Means clustering based on Age, Gender, Annual Income, and Spending Score, then visualizes the resulting segments in 2D using PCA. The goal is to move from a one-size-fits-all marketing approach to targeted, segment-specific strategies.

## Dataset
**Source:** https://www.kaggle.com/datasets/vjchoudhary7/customer-segmentation-tutorial-in-python
200 customer records with 5 columns: CustomerID, Genre (Gender), Age, Annual Income (k$), Spending Score (1-100). No missing values, no duplicates.

## Approach
1. **Data preparation:** Checked for missing values (0 found) and duplicates (0 found). Label-encoded the Genre/Gender column (binary: Male/Female). Dropped CustomerID from the feature set since it's just an identifier.
2. **Feature scaling:** Applied StandardScaler to all features. This is critical for K-Means because it clusters based on Euclidean distance — without scaling, Annual Income (range up to 137) would dominate the distance calculation purely due to its larger numeric range compared to Spending Score (1-100) or Age (18-70), producing distorted clusters.
3. **Elbow Method:** Ran K-Means for K=1 through K=10 and plotted inertia (within-cluster sum of squares) to find the point of diminishing returns. **K=5** was selected as the optimal number of clusters.
4. **Model training:** Trained K-Means with K=5, assigned each customer to a cluster.
5. **Cluster profiling:** Computed the average Age, Income, and Spending Score per cluster, and named each cluster based on its business meaning.
6. **PCA visualization:** Reduced the feature space to 2 dimensions to visualize how well-separated the 5 clusters are.

## Cluster Profiles & Business Names

| Cluster | Age | Avg Income (k$) | Avg Spending Score | Count | Business Name |
|---|---|---|---|---|---|
| 0 | 32.7 | 86.5 | 82.1 | 39 | **Premium Shoppers** — high income, high spending |
| 1 | 36.5 | 89.5 | 18.0 | 29 | **Careful Affluent** — high income, low spending |
| 2 | 49.8 | 49.2 | 40.1 | 43 | **Standard Customers** — mid income, mid spending, older |
| 3 | 24.9 | 39.7 | 61.2 | 54 | **Aspirational Spenders** — younger, moderate income, high spending |
| 4 | 55.7 | 53.7 | 36.8 | 35 | **Mature Moderate Spenders** — older, mid income, low-mid spending |

## PCA Results
- **PC1 explains 33.7%** of total variance
- **PC2 explains 26.2%** of total variance
- **Combined, the 2 components explain 59.9%** of total variance — meaning the 2D visualization is a reasonably faithful (though not complete) simplification of the full 4-feature space. About 40% of the variation between customers isn't visible in the 2D plot, so cluster separation seen visually is a partial, not full, picture.

## Key Observations
1. **Income and Spending Score are the primary drivers of segmentation** — the five clusters split cleanly along combinations of these two dimensions (high/low income × high/low spending), while Age acts as a secondary differentiator (e.g. distinguishing the older "Standard" and "Mature Moderate" segments from the younger "Aspirational" segment).
2. **The largest segment (Cluster 3, "Aspirational Spenders," n=54)** consists of younger customers with below-average income but above-average spending — a segment worth watching for over-extension risk, but also highly responsive to promotions.
3. **The "Careful Affluent" segment (Cluster 1, n=29)** has the highest average income (89.5k) but the lowest average spending score (18.0) — a clear untapped-value segment, since they have spending power that isn't being converted into mall spending.
4. Only 59.9% of variance is captured in the 2D PCA plot, so while it's a useful visualization, some real distinctions between customers exist in dimensions not shown on the chart.
5. Segment sizes are reasonably balanced (29-54 customers per cluster out of 200), meaning no single tiny or dominant segment is skewing the analysis.

## Business Insights & Recommendations
- **Premium Shoppers (Cluster 0):** Highest priority for retention — VIP loyalty programs, early access to sales, personalized premium service.
- **Careful Affluent (Cluster 1):** The biggest opportunity segment — high income but low engagement. Investigate why (loyalty elsewhere? inconvenient offerings?) and target with personalized, higher-end offers to unlock latent spending power.
- **Aspirational Spenders (Cluster 3):** Largest segment and price-sensitive but highly engaged — installment plans, loyalty discounts, and targeted promotions will resonate well here.
- **Standard Customers (Cluster 2) & Mature Moderate Spenders (Cluster 4):** Lower priority for expensive campaigns — general seasonal promotions and simple cross-sell offers are more cost-effective for these segments.

## Conclusions
K-Means clustering with K=5 successfully separated mall customers into distinct, business-meaningful segments primarily along income and spending behavior. The clearest actionable opportunity is the "Careful Affluent" segment — customers with high income but low current spending — since converting even a fraction of this group into higher spenders would have an outsized revenue impact compared to the already price-sensitive segments.

## Repository Contents
- `customer_segmentation.ipynb` — Full clustering, PCA, and analysis workflow
- `elbow_method.png` — Elbow method plot used to select K=5
- `pca_clusters.png` — 2D PCA visualization of the 5 customer segments
- `README.md` — This file

## How to Run
1. Download the dataset CSV from the Kaggle link above (or the Google Drive backup) and save it as `mall_customers.csv` in the same folder as `customer_segmentation.ipynb`
2. Run `pip install pandas numpy matplotlib seaborn scikit-learn` if not already installed
3. Open `customer_segmentation.ipynb` in Jupyter and run all cells
