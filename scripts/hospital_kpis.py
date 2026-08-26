import pandas as pd
import numpy as np

# Load Dataset

df = pd.read_csv("../data/processed/hospital_cleaned.csv")

print("Dataset Loaded Successfully")
print(df.head())

# Convert Date Columns

df["Admission_Date"] = pd.to_datetime(df["Admission_Date"])
df["Discharge_Date"] = pd.to_datetime(df["Discharge_Date"])

# Calculate Length of Stay

df["Calculated_LOS"] = (
    df["Discharge_Date"] - df["Admission_Date"]
).dt.days

# KPI 1 : Total Admissions

total_admissions = df["Patient_ID"].count()

# KPI 2 : Average Length of Stay

average_los = df["Calculated_LOS"].mean()


# KPI 3 : Readmission Rate

readmitted_patients = (
    df["Readmission"]
    .astype(str)
    .str.lower()
    .eq("yes")
    .sum()
)

readmission_rate = (
    readmitted_patients / total_admissions
) * 100


# KPI 4 : Average Patient Satisfaction

average_satisfaction = df["Patient Satisfaction Score"].mean()


# KPI 5 : Average Waiting Time

average_waittime = df["Patient Waittime"].mean()


# KPI 6 : Total Treatment Cost

total_cost = df["Total_Cost"].sum()


# Monthly Admissions

df["Admission_Date"] = pd.to_datetime(df["Admission_Date"])
df["Month"] = df["Admission_Date"].dt.to_period("M").astype(str)

monthly_admissions = (
    df.groupby("Month")
      .size()
      .to_frame(name="Admissions")
      .reset_index()
)

# Department Summary

department_summary = (
    df.groupby("Department Referral")
      .agg(
          Total_Admissions=("Patient_ID", "count"),
          Average_LOS=("Calculated_LOS", "mean"),
          Average_Wait_Time=("Patient Waittime", "mean"),
          Average_Satisfaction=("Patient Satisfaction Score", "mean"),
          Total_Cost=("Total_Cost", "sum")
      )
      .reset_index()
)

# KPI Summary Table

kpi_summary = pd.DataFrame({
    "KPI": [
        "Total Admissions",
        "Average Length of Stay",
        "Readmission Rate (%)",
        "Average Satisfaction",
        "Average Wait Time",
        "Total Treatment Cost"
    ],
    "Value": [
        total_admissions,
        round(average_los,2),
        round(readmission_rate,2),
        round(average_satisfaction,2),
        round(average_waittime,2),
        round(total_cost,2)
    ]
})


# Print KPIs

print("\n========== HOSPITAL KPI SUMMARY ==========\n")

print(kpi_summary)


# Export Excel for Tableau

with pd.ExcelWriter("../data/processed/hospital_final_dataset.xlsx") as writer:

    df.to_excel(writer,
                sheet_name="Patient_Data",
                index=False)

    department_summary.to_excel(writer,
                                sheet_name="Department_Summary",
                                index=False)

    monthly_admissions.to_excel(writer,
                                sheet_name="Monthly_Admissions",
                                index=False)

    kpi_summary.to_excel(writer,
                         sheet_name="KPI_Summary",
                         index=False)

print("\n hospital_final_dataset.xlsx created successfully!")