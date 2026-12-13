"""Generate the SYNTHETIC HR employee dataset (seed 42, 1,500 employees).

No real employee data. Attrition is simulated from plausible drivers:
overtime, low job satisfaction, low tenure, low salary band, and higher
churn departments (Sales, Support).
"""
import numpy as np
import pandas as pd
import pathlib

np.random.seed(42)
root = pathlib.Path(__file__).parent
(root / "data").mkdir(exist_ok=True)

n = 1500
departments = ["Engineering", "Sales", "Operations", "Support", "Marketing", "Finance", "HR"]
dept_p = [0.28, 0.18, 0.16, 0.12, 0.10, 0.08, 0.08]
department = np.random.choice(departments, size=n, p=dept_p)

roles = {
    "Engineering": ["Software Engineer", "Data Engineer", "QA Engineer", "DevOps Engineer", "Engineering Manager"],
    "Sales": ["Account Executive", "Sales Representative", "Business Development Rep", "Sales Manager"],
    "Operations": ["Operations Analyst", "Logistics Coordinator", "Process Associate", "Operations Manager"],
    "Support": ["Support Agent", "Customer Success Associate", "Support Team Lead"],
    "Marketing": ["Marketing Executive", "Content Specialist", "SEO Analyst", "Marketing Manager"],
    "Finance": ["Accountant", "Finance Analyst", "Payroll Officer", "Finance Manager"],
    "HR": ["HR Officer", "Recruiter", "HR Assistant", "HR Manager"],
}
job_role = [np.random.choice(roles[d]) for d in department]

age_band = np.random.choice(
    ["18-24", "25-34", "35-44", "45-54", "55+"], size=n, p=[0.12, 0.38, 0.28, 0.15, 0.07]
)
tenure_years = np.random.gamma(shape=1.8, scale=3.2, size=n).round(1).clip(0, 25)

# Salary band rises loosely with tenure
band_base = tenure_years / 25 * 2.2 + np.random.normal(0, 0.9, size=n)
band_idx = np.clip(np.floor(band_base + 0.6), 0, 4).astype(int)
band_labels = ["Under £30k", "£30k-£45k", "£45k-£60k", "£60k-£85k", "Over £85k"]
salary_band = [band_labels[i] for i in band_idx]

job_satisfaction = np.random.choice([1, 2, 3, 4, 5], size=n, p=[0.08, 0.17, 0.30, 0.28, 0.17])
overtime = np.where(np.random.random(n) < 0.28, "Yes", "No")

logit = (
    -1.7
    + np.where(overtime == "Yes", 0.9, 0.0)
    + (3 - job_satisfaction) * 0.45
    - 0.06 * tenure_years
    + np.where(age_band == "18-24", 0.4, 0.0)
    + np.where(department == "Sales", 0.5, 0.0)
    + np.where(department == "Support", 0.35, 0.0)
    + np.where(band_idx == 0, 0.5, 0.0)
    + np.where(band_idx == 1, 0.2, 0.0)
    + np.random.normal(0, 0.6, n)
)
prob = 1 / (1 + np.exp(-logit))
attrition = (np.random.random(n) < prob).astype(int)

df = pd.DataFrame(
    {
        "employee_id": [f"E{1001 + i}" for i in range(n)],
        "department": department,
        "job_role": job_role,
        "age_band": age_band,
        "tenure_years": tenure_years,
        "salary_band": salary_band,
        "job_satisfaction": job_satisfaction,
        "overtime": overtime,
        "attrition": attrition,
    }
)
df.to_csv(root / "data" / "employees.csv", index=False)
print(f"Wrote {len(df)} rows, attrition rate {df.attrition.mean():.4f}")
