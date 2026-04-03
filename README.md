# Excel Data Cleaner (Automated Salary Pre-processing)

A Python-based data cleaning tool designed to handle missing values, infinite numbers, negative entries, and statistical outliers in employee salary datasets. This project focuses on preparing "dirty" CSV data for accurate analysis or Machine Learning models.

## 🚀 Features
* **Missing Value Imputation:** Automatically replaces `NaN` or missing salary entries with a rounded mean (average).
* **Anomaly Handling:** Detects and replaces negative salary values.
* **Outlier Removal:** Uses the **Z-Score** method (Standard Deviation) to filter out extreme values that fall outside the $3\sigma$ range.
* **Infinity Correction:** Replaces `inf` and `-inf` values to prevent calculation errors.
* **Duplicate Removal:** Ensures every record in the final dataset is unique.

## 🛠️ Built With
* **Python 3.x**
* **Pandas:** For data manipulation and CSV handling.
* **NumPy:** For mathematical operations and handling infinite/null values.

## 📋 How It Works
1.  **Input:** The script reads a raw file named `deepanshu2.csv`.
2.  **Cleaning:** * Calculates the mean salary and rounds it to the nearest whole number.
    * Fills gaps and replaces negative values with this rounded average.
    * Filters rows using the formula: $(\mu - 3\sigma) \leq \text{salary} \leq (\mu + 3\sigma)$.
3.  **Output:** Saves a clean, ready-to-use version as `cleaned-data.csv`.

## ⚙️ Installation & Usage
1. Clone the repository:
   ```bash
   git clone [https://github.com/Deepanshujha2911/PROJECT2.git](https://github.com/Deepanshujha2911/PROJECT2.git)
