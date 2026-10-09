# 🧹 Salary Data Cleaner — Automated CSV Pre-processing

A Python automation tool that takes a raw, messy employee salary CSV and produces a clean, analysis-ready dataset — handling every common data quality problem in one script.

---

## 📌 The Problem This Solves

Raw HR or payroll datasets are rarely clean. They come with missing entries, corrupted values, negative numbers that shouldn't exist, and extreme outliers that can throw off any analysis or ML model trained on them. Manually fixing these one by one is slow and inconsistent. This script automates the entire process.

---

## ⚙️ What the Script Does (Step by Step)

| Step | Problem Detected | Fix Applied |
|------|-----------------|-------------|
| 1 | `NaN` / missing salary values | Replaced with rounded column mean |
| 2 | `inf` / `-inf` values | Replaced with `NaN`, then mean-filled |
| 3 | Negative salary values | Replaced with rounded column mean |
| 4 | Statistical outliers (extreme highs/lows) | Removed using Z-Score method (±3σ) |
| 5 | Duplicate records | Dropped, keeping first occurrence |

### The Outlier Formula Used
Values are kept only if they fall within:

$$(\mu - 3\sigma) \leq \text{salary} \leq (\mu + 3\sigma)$$

Where μ = mean salary and σ = standard deviation. Anything outside this range is treated as an error, not a real data point.

---

## 📊 Before vs After (Sample)

| Employee | Raw Salary | Issue | Cleaned Salary |
|----------|-----------|-------|----------------|
| Row 3 | NaN | Missing value | 52,400 (mean) |
| Row 7 | -8000 | Invalid negative | 52,400 (mean) |
| Row 12 | inf | Corrupted entry | 52,400 (mean) |
| Row 19 | 9,500,000 | Extreme outlier | ❌ Row removed |
| Row 24 | 51,000 | Clean | 51,000 ✅ |

*Input file: `deepanshu2.csv` → Output file: `cleaned-data.csv`*

---

## 🛠️ Tech Stack

- **Python 3**
- **Pandas** — data loading, imputation, duplicate removal
- **NumPy** — infinity detection, Z-score calculation

---

## 🚀 How to Run

```bash
# 1. Clone the repo
git clone https://github.com/Deepanshujha2911/Salary-Data-Cleaner.git
cd PROJECT2

# 2. Install dependencies
pip install pandas numpy

# 3. Run the cleaner
python excelsheet_cleaner.py
```

The cleaned output will be saved as `cleaned-data.csv` in the same directory.

---

## 📁 File Structure

```
PROJECT2/
│
├── excelsheet_cleaner.py   # Main cleaning script
├── deepanshu2.csv          # Raw input dataset
├── cleaned-data.csv        # Output: clean, ready-to-use data
└── README.md
```

---

## 💡 What I Learned

- How to identify and handle the 5 most common data quality issues in real datasets
- The statistical reasoning behind Z-score outlier detection vs. simple min/max cutoffs
- Why mean imputation works for salary data (vs. median or mode in other contexts)
- How to build a reusable cleaning pipeline that works on any salary CSV, not just one specific file

---

## 🔗 Related Projects

- [Star Data Visualization](https://github.com/Deepanshujha2911/PROJECTS) — Matplotlib & Pandas analysis
- [Jarvis Voice Assistant](https://github.com/Deepanshujha2911/PROJECT3) — Python automation with speech
