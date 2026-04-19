"""
HR Attrition Data Cleaning Script
Dataset: IBM HR Analytics Employee Attrition (Kaggle)
Author: [Your Name]
"""

import pandas as pd
import numpy as np
import os

# ─────────────────────────────────────────
# 1. LOAD DATA
# ─────────────────────────────────────────
RAW_PATH = "WA_Fn-UseC_-HR-Employee-Attrition.csv"
OUTPUT_PATH = "data/hr_attrition_clean.csv"

os.makedirs("data", exist_ok=True)

df = pd.read_csv(RAW_PATH)

print("=" * 50)
print("RAW DATA OVERVIEW")
print("=" * 50)
print(f"Shape: {df.shape}")
print(f"\nNull values:\n{df.isnull().sum()[df.isnull().sum() > 0]}")
print(f"\nData types:\n{df.dtypes}")


# ─────────────────────────────────────────
# 2. DROP USELESS COLUMNS
# (These columns have only 1 unique value — no analytical use)
# ─────────────────────────────────────────
cols_to_drop = ["EmployeeCount", "Over18", "StandardHours"]
df.drop(columns=cols_to_drop, inplace=True)
print(f"\n✅ Dropped constant columns: {cols_to_drop}")


# ─────────────────────────────────────────
# 3. ENCODE ATTRITION AS NUMERIC FLAG
# ─────────────────────────────────────────
df["Attrition_Flag"] = df["Attrition"].map({"Yes": 1, "No": 0})
print("✅ Created Attrition_Flag (Yes=1, No=0)")


# ─────────────────────────────────────────
# 4. CREATE AGE BANDS
# ─────────────────────────────────────────
bins = [18, 25, 35, 45, 55, 100]
labels = ["18-25", "26-35", "36-45", "46-55", "55+"]
df["Age_Band"] = pd.cut(df["Age"], bins=bins, labels=labels, right=True)
print("✅ Created Age_Band column")


# ─────────────────────────────────────────
# 5. TENURE BANDS (Years at Company)
# ─────────────────────────────────────────
tenure_bins = [0, 2, 5, 10, 20, 100]
tenure_labels = ["0-2 yrs", "3-5 yrs", "6-10 yrs", "11-20 yrs", "20+ yrs"]
df["Tenure_Band"] = pd.cut(
    df["YearsAtCompany"],
    bins=tenure_bins,
    labels=tenure_labels,
    right=True
)
print("✅ Created Tenure_Band column")


# ─────────────────────────────────────────
# 6. SALARY BANDS
# ─────────────────────────────────────────
salary_bins = [0, 3000, 6000, 10000, 20000]
salary_labels = ["Low (<3K)", "Mid (3K-6K)", "High (6K-10K)", "Very High (10K+)"]
df["Salary_Band"] = pd.cut(
    df["MonthlyIncome"],
    bins=salary_bins,
    labels=salary_labels,
    right=True
)
print("✅ Created Salary_Band column")


# ─────────────────────────────────────────
# 7. OVERTIME LABEL (readable version)
# ─────────────────────────────────────────
df["Overtime_Label"] = df["OverTime"].map({"Yes": "Works Overtime", "No": "No Overtime"})
print("✅ Created Overtime_Label column")


# ─────────────────────────────────────────
# 8. SATISFACTION LABELS
# (converts numeric 1-4 ratings to readable text)
# ─────────────────────────────────────────
satisfaction_map = {1: "Low", 2: "Medium", 3: "High", 4: "Very High"}

df["JobSatisfaction_Label"]       = df["JobSatisfaction"].map(satisfaction_map)
df["WorkLifeBalance_Label"]       = df["WorkLifeBalance"].map(satisfaction_map)
df["EnvironmentSatisfaction_Label"] = df["EnvironmentSatisfaction"].map(satisfaction_map)
df["RelationshipSatisfaction_Label"] = df["RelationshipSatisfaction"].map(satisfaction_map)
print("✅ Created satisfaction label columns")


# ─────────────────────────────────────────
# 9. STANDARDISE TEXT COLUMNS
# ─────────────────────────────────────────
text_cols = ["Department", "JobRole", "Gender", "MaritalStatus",
             "BusinessTravel", "EducationField"]
for col in text_cols:
    df[col] = df[col].str.strip().str.title()
print("✅ Standardised text column casing")


# ─────────────────────────────────────────
# 10. FINAL CHECKS
# ─────────────────────────────────────────
print("\n" + "=" * 50)
print("CLEANED DATA OVERVIEW")
print("=" * 50)
print(f"Shape: {df.shape}")
print(f"Null values: {df.isnull().sum().sum()} total")
print(f"\nAttrition Rate: {df['Attrition_Flag'].mean()*100:.1f}%")
print(f"Total Employees: {len(df)}")
print(f"Employees who left: {df['Attrition_Flag'].sum()}")
print(f"\nAttrition by Department:\n{df.groupby('Department')['Attrition_Flag'].mean().mul(100).round(1)}")
print(f"\nNew columns added:\n{[c for c in df.columns if c not in pd.read_csv(RAW_PATH).columns]}")


# ─────────────────────────────────────────
# 11. EXPORT
# ─────────────────────────────────────────
df.to_csv(OUTPUT_PATH, index=False)
print(f"\n✅ Clean file saved to: {OUTPUT_PATH}")
print("Ready to import into Power BI!")
