# 👥 HR Attrition Analytics Dashboard

An end-to-end HR analytics project analyzing employee attrition across departments, roles, age groups, and satisfaction levels — built to help organizations identify **why employees leave** and **who is most at risk.**

---

## 📌 Problem Statement

Employee attrition is one of the most costly challenges for any organization. Replacing a single employee can cost **50–200% of their annual salary** in recruiting, onboarding, and lost productivity. This project answers:

- What is the overall attrition rate and which departments are most affected?
- Which employee profiles (age, role, tenure) are highest risk?
- Do factors like overtime, salary, and job satisfaction predict attrition?

---

## 📊 Dashboard Pages

### Page 1 — Overview
High-level snapshot of attrition across the organization.

| KPI | Value |
|---|---|
| Total Employees | 1,470 |
| Employees Left | 237 |
| Overall Attrition Rate | 16.12% |

**Key Finding:** Sales department has the highest attrition at **20.63%**, followed by Human Resources at **19.05%**.

---

### Page 2 — Employee Deep Dive
Breaks down attrition by age, job role, tenure, and overtime status.

**Key Findings:**
- Employees aged **18–25 have the highest attrition (~47%)** — early career employees are most likely to leave
- **Sales Representatives** are the highest-risk role at ~40% attrition rate
- Attrition **spikes in the first 2 years** of tenure then drops significantly
- Employees who **work overtime leave at nearly double the rate** of those who don't

---

### Page 3 — Satisfaction Analysis
Explores the relationship between satisfaction metrics, salary, and attrition.

**Key Findings:**
- Employees with **low job satisfaction leave at 23%** — nearly double those with very high satisfaction
- **Poor work-life balance** is the single strongest satisfaction predictor of attrition (30%+)
- **Low salary band (<$3K/month)** correlates with dramatically higher attrition — compensation is a major retention lever

---

## 🛠️ Tools & Technologies

| Tool | Usage |
|---|---|
| **Python 3.10+** | Data cleaning and feature engineering |
| **Pandas** | Data wrangling, column creation, encoding |
| **Power BI Desktop** | Dashboard design, DAX measures, interactivity |
| **DAX** | Custom measures for Attrition Rate, Employees Left |
| **Kaggle** | Source dataset |

---

## 🗂️ Project Structure

```
HR-Attrition-Dashboard/
│
├── hr_attrition_cleaning.py       # Python data cleaning script
│
├── data/
│   ├── WA_Fn-UseC_-HR-Employee-Attrition.csv   # Raw dataset (not included)
│   └── hr_attrition_clean.csv                  # Cleaned dataset (auto-generated)
│
├── hr_attrition_dashboard.pbix    # Power BI dashboard file
├── hr_attrition_dashboard.pdf     # Static export of all 3 dashboard pages
│
└── README.md
```

---

## 🧹 Data Cleaning & Feature Engineering

The raw IBM dataset was cleaned and enriched using `hr_attrition_cleaning.py`:

| Step | Description |
|---|---|
| Dropped constant columns | Removed `EmployeeCount`, `Over18`, `StandardHours` (single-value columns) |
| Attrition Flag | Encoded `Attrition` → `Attrition_Flag` (Yes=1, No=0) for numeric calculations |
| Age Bands | Created `Age_Band` groups: 18–25, 26–35, 36–45, 46–55, 55+ |
| Tenure Bands | Created `Tenure_Band` from `YearsAtCompany`: 0–2 yrs, 3–5 yrs, etc. |
| Salary Bands | Grouped `MonthlyIncome` into Low / Mid / High / Very High |
| Satisfaction Labels | Converted numeric 1–4 scores → Low / Medium / High / Very High text labels |
| Text Standardisation | Stripped whitespace and standardised casing on all categorical columns |

---

## 📐 DAX Measures

```dax
Total Employees = COUNT(hr_attrition_clean[EmployeeNumber])

Employees Left = SUM(hr_attrition_clean[Attrition_Flag])

Attrition Rate = DIVIDE([Employees Left], [Total Employees], 0)
```

---

## 🚀 How to Reproduce

### Step 1 — Get the Dataset
Download `WA_Fn-UseC_-HR-Employee-Attrition.csv` from [Kaggle](https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset) and place it in the `data/` folder.

### Step 2 — Run the Cleaning Script
```bash
pip install pandas numpy
python hr_attrition_cleaning.py
```
This generates `data/hr_attrition_clean.csv` with all engineered features.

### Step 3 — Open in Power BI
1. Open `hr_attrition_dashboard.pbix` in **Power BI Desktop**
2. Go to **Transform Data → Data Source Settings**
3. Update the file path to your local `hr_attrition_clean.csv`
4. Click **Refresh** — all 3 pages will update automatically

---

## 🔍 Key Concepts Practiced

- End-to-end analytics pipeline: raw data → cleaning → visualization
- Feature engineering with `pd.cut()` for binning continuous variables
- Encoding categorical variables for BI tools
- DAX measure creation in Power BI
- Multi-page dashboard design with consistent slicers and KPIs
- Insight-driven visual titling (business storytelling)
- Identifying attrition risk factors through exploratory analysis

---

## 💡 Business Recommendations (Based on Analysis)

1. **Prioritise retention programs for Sales dept** — 20.63% attrition is unsustainable and directly impacts revenue
2. **Review overtime policies** — employees on overtime leave at nearly double the rate; workload redistribution could significantly reduce attrition
3. **Strengthen onboarding for new hires** — attrition spikes in years 0–2; structured mentoring programs in this window would have the highest ROI
4. **Address compensation for low salary band** — salary is the strongest single predictor of attrition in this dataset
5. **Focus engagement programs on 18–25 age group** — nearly half of this cohort leaves; early career development programs can improve retention

---

## 📷 Dashboard Preview

> Open `hr_attrition_dashboard.pdf` for a full static export of all 3 dashboard pages.

---

## 📝 Dataset

- **Source:** [IBM HR Analytics Employee Attrition & Performance — Kaggle](https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset)
- **Records:** 1,470 employees, 35 features
- The raw CSV is **not included** in this repo. Download and add it manually as per Step 1.

---

*Built to practice end-to-end HR analytics — from raw data cleaning to actionable business insights 📊*
