# Assignment 1: Dataset Exploration \& Problem Framing

## 📂 Dataset Overview

**Dataset:** Hotel Booking Demand
**Source:** [Kaggle - Hotel Booking Demand](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand)

The dataset contains booking information for a city hotel and a resort hotel, including booking dates, length of stay, number of guests, deposit type, customer type, market segment, and whether or not the booking was cancelled. It covers bookings due to arrive between July 2015 and August 2017.

119,390 bookings, 32 features, overall cancellation rate \~37%

## 💼 Business Problem(s)

* Hotels lose significant revenue when guests cancel bookings, especially last-minute, since rooms often can't be resold in time.
* Revenue and operations teams need to know **in advance** which bookings are at high risk of cancellation, so they can:

  * Apply targeted overbooking strategies to offset expected cancellations.
  * Require deposits or confirmations from high-risk segments.
  * Prioritize marketing/retention efforts (e.g., reminder emails) for at-risk bookings.

## 🤖 ML Problem Framing

**Type:** Classification (Binary)

This is a classification problem because the outcome we want to predict — whether a booking will be cancelled — is a discrete, binary label (Yes/No), not a continuous number (which would be regression) or an unlabeled grouping task (which would be clustering).

## 🎯 Target Variable \& Key Features

**Target variable:** `is\_canceled` (0 = booking honored, 1 = booking cancelled)

**Key features:**

|Feature|Why it matters|
|-|-|
|`lead\_time`|Days between booking date and arrival — longer lead time often correlates with higher cancellation risk|
|`deposit\_type`|Whether a deposit was required/refundable — a strong behavioral signal|
|`customer\_type`|Transient, contract, group, etc. — different segments cancel differently|
|`previous\_cancellations`|Past behavior is a strong predictor of future behavior|
|`total\_of\_special\_requests`|More engaged guests (more requests) tend to cancel less|
|`market\_segment`|Online TA, corporate, direct, etc. — channel affects reliability|
|`adr` (Average Daily Rate)|Price sensitivity may relate to cancellation likelihood|
|`arrival\_date\_month`|Seasonality effects on booking reliability|

## 🔍 Three Key Observations

1. **Lead time drives cancellations:** Bookings made far in advance have a meaningfully higher cancellation rate than last-minute bookings.
2. **Hotel type matters:** City Hotel bookings cancel more often than Resort Hotel bookings, suggesting different guest intent (business vs. leisure travel).
3. **Deposit type is a red flag, not a safeguard:** Bookings marked "Non Refund" actually show a *higher* cancellation rate than "No Deposit" bookings — likely tied to specific agent/channel booking patterns rather than genuine guest commitment, and worth deeper investigation before using naively as a model feature.
4. swap in the same three points above (rewritten in your own words is even better).

## 📁 Repository Contents

* `analysis.ipynb` — Full Pandas-based exploration (shape, dtypes, missing values, summary stats, feature breakdowns)
* `data/hotel\_bookings.csv` — Raw dataset (download from Kaggle link above; not committed if too large — see `.gitignore`)
* `README.md` — This file

