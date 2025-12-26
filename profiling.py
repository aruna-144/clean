import pandas as pd

df = pd.read_csv("candidate.csv")
print(df.head())

profile = {}

for col in df.columns:
    col_issues = []

    # missing values
    if df[col].isna().sum() > 0:
        col_issues.append("missing_values")

    # mixed data types
    if df[col].apply(type).nunique() > 1:
        col_issues.append("mixed_data_types")

    # numeric anomalies
    if df[col].dtype in ["int64", "float64"]:
        if (df[col] < 0).any():
            col_issues.append("negative_values")

        if (df[col] == 0).any():
            col_issues.append("zero_values")

    # duplicate detection
    if df[col].duplicated().any():
        col_issues.append("duplicate_values")

    if col_issues:
        profile[col] = col_issues

print(profile)
