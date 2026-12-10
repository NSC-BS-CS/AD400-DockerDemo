"""Summarize job postings by work type: how many postings, and median salary.

Reads job_postings_sample.csv from the current folder and writes summary.csv.
"""
import pandas as pd

df = pd.read_csv("job_postings_sample.csv")

# Clean the labels: "Full-time", "Full Time" and "full-time" become one group
df["work_type"] = df["work_type"].str.strip().str.lower().str.replace(" ", "-")

# Midpoint of the posted salary range
df["salary_mid"] = (df["salary_min"] + df["salary_max"]) / 2

summary = (
    df.groupby("work_type")
      .agg(postings=("job_id", "count"),
           median_salary=("salary_mid", "median"))
      .round(0)
      .sort_values("postings", ascending=False)
)

summary.to_csv("summary.csv")
print(summary)
print("\nWrote summary.csv")
