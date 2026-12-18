import pandas as pd
import numpy as np
# 1. Dataset Connection
file_path = r"C:\Users\hp\Desktop\HR_Attrition Project1\HR_Attrition_Project.csv"
df = pd.read_csv(file_path)
print("=" * 60)
print("HR ANALYTICS - EXCEL DATA ANALYSIS")
print("=" * 60)
# 2. Dataset Information
print("\n1. DATASET INFORMATION")
print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])
print("Total Employees:", df["EmployeeID"].nunique())
# 3. Column Information
print("\n2. COLUMN NAMES")
print(df.columns.tolist())
# 4. Data Types
print("\n3. DATA TYPES")
print(df.dtypes)
# 5. Dataset Preview
print("\n4. FIRST FIVE RECORDS")
print(df.head())
# 6. Dataset Statistics
print("\n5. STATISTICAL SUMMARY")
print(df.describe(include="all"))
# 7. Missing Values
print("\n6. MISSING VALUE ANALYSIS")
missing = df.isnull().sum()
print(missing)
# 8. Duplicate Analysis
print("\n7. DUPLICATE ANALYSIS")
print("Duplicate Records:", df.duplicated().sum())
print("Duplicate Employee IDs:", df["EmployeeID"].duplicated().sum())
# 9. Attrition Count
print("\n8. ATTRITION ANALYSIS")
attrition = df["Attrition"].value_counts()
print(attrition)
# 10. Attrition Percentage
print("\n9. ATTRITION PERCENTAGE")
print((df["Attrition"].value_counts(normalize=True) * 100).round(2))
# 11. Department Analysis
print("\n10. DEPARTMENT ANALYSIS")
print(df["Department"].value_counts())
# 12. Department Attrition
print("\n11. DEPARTMENT WISE ATTRITION")
print(pd.crosstab(df["Department"], df["Attrition"]))
# 13. Gender Analysis
print("\n12. GENDER ANALYSIS")
print(df["Gender"].value_counts())
# 14. Gender Attrition
print("\n13. GENDER WISE ATTRITION")
print(pd.crosstab(df["Gender"], df["Attrition"]))
# 15. Salary Analysis
print("\n14. SALARY ANALYSIS")
print("Average Salary:", round(df["MonthlyIncome"].mean(), 2))
print("Maximum Salary:", df["MonthlyIncome"].max())
print("Minimum Salary:", df["MonthlyIncome"].min())
print("Median Salary:", df["MonthlyIncome"].median())
# 16. Department Salary
print("\n15. DEPARTMENT WISE SALARY")
print(df.groupby("Department")["MonthlyIncome"].agg(
    ["mean", "min", "max", "median"]
).round(2))
# 17. Age Analysis
print("\n16. AGE ANALYSIS")
print("Average Age:", round(df["Age"].mean(), 2))
print("Minimum Age:", df["Age"].min())
print("Maximum Age:", df["Age"].max())
# 18. Age Group Analysis
print("\n17. AGE GROUP ANALYSIS")
df["AgeGroup"] = pd.cut(
    df["Age"],
    bins=[0, 25, 35, 45, 55, 100],
    labels=["Below 25", "25-35", "36-45", "46-55", "Above 55"]
)
print(df["AgeGroup"].value_counts().sort_index())
# 19. Overtime Analysis
print("\n18. OVERTIME ANALYSIS")
print(pd.crosstab(df["OverTime"], df["Attrition"]))
# 20. Job Role Analysis
print("\n19. JOB ROLE ANALYSIS")
print(df["JobRole"].value_counts())
# 21. Job Role Attrition
print("\n20. JOB ROLE WISE ATTRITION")
print(pd.crosstab(df["JobRole"], df["Attrition"]))
# 22. Job Satisfaction
print("\n21. JOB SATISFACTION")
print(df["JobSatisfaction"].value_counts().sort_index())
# 23. Environment Satisfaction
print("\n22. ENVIRONMENT SATISFACTION")
print(df["EnvironmentSatisfaction"].value_counts().sort_index())
# 24. Work Life Balance
print("\n23. WORK LIFE BALANCE")
print(df["WorkLifeBalance"].value_counts().sort_index())
# 25. Performance Rating
print("\n24. PERFORMANCE RATING")
print(df["PerformanceRating"].value_counts().sort_index())
# 26. Experience Analysis
print("\n25. WORK EXPERIENCE ANALYSIS")
print("Average Experience:", round(df["TotalWorkingYears"].mean(), 2))
print("Average Company Years:", round(df["YearsAtCompany"].mean(), 2))
# 27. Experience vs Attrition
print("\n26. EXPERIENCE VS ATTRITION")
print(df.groupby("Attrition")["TotalWorkingYears"].mean().round(2))
# 28. Business Travel
print("\n27. BUSINESS TRAVEL ANALYSIS")
print(df["BusinessTravel"].value_counts())
# 29. Education Field
print("\n28. EDUCATION FIELD ANALYSIS")
print(df["EducationField"].value_counts())
# 30. Training Analysis
print("\n29. TRAINING ANALYSIS")
print(df["TrainingTimesLastYear"].value_counts().sort_index())
# 31. Salary Hike Analysis
print("\n30. SALARY HIKE ANALYSIS")
print(df.groupby("Attrition")["PercentSalaryHike"].mean().round(2))
# 32. Stock Option Analysis
print("\n31. STOCK OPTION ANALYSIS")
print(pd.crosstab(df["StockOptionLevel"], df["Attrition"]))
# 33. Distance Analysis
print("\n32. DISTANCE FROM HOME ANALYSIS")
print(df.groupby("Attrition")["DistanceFromHomeKM"].mean().round(2))
# 34. Job Level Analysis
print("\n33. JOB LEVEL ANALYSIS")
print(pd.crosstab(df["JobLevel"], df["Attrition"]))
# 35. Department Experience
print("\n34. DEPARTMENT EXPERIENCE ANALYSIS")
print(df.groupby("Department")["YearsAtCompany"].mean().round(2))
# 36. Department Overtime
print("\n35. DEPARTMENT OVERTIME ANALYSIS")
print(pd.crosstab(df["Department"], df["OverTime"]))
# 37. Attrition and Satisfaction
print("\n36. ATTRITION VS JOB SATISFACTION")
print(pd.crosstab(df["JobSatisfaction"], df["Attrition"]))
# 38. Attrition and Work Life Balance
print("\n37. ATTRITION VS WORK LIFE BALANCE")
print(pd.crosstab(df["WorkLifeBalance"], df["Attrition"]))
# 39. Attrition and Environment
print("\n38. ATTRITION VS ENVIRONMENT SATISFACTION")
print(pd.crosstab(df["EnvironmentSatisfaction"], df["Attrition"]))
# 40. Final Analysis Summary
print("\n39. FINAL ANALYSIS SUMMARY")
print("Total Employees:", len(df))
print("Total Attrition Cases:", (df["Attrition"] == "Yes").sum())
print("Total Active Employees:", (df["Attrition"] == "No").sum())
print("Average Monthly Salary:", round(df["MonthlyIncome"].mean(), 2))
# 41. Export Results to Excel
with pd.ExcelWriter("HR_Analytics_Complete_Report.xlsx") as writer:
    df.to_excel(writer, sheet_name="Employee_Data", index=False)
    missing.to_frame("Missing_Count").to_excel(
        writer, sheet_name="Missing_Values"
    )
    attrition.to_frame("Employee_Count").to_excel(
        writer, sheet_name="Attrition"
    )
    df.groupby("Department").size().to_frame(
        "Employee_Count"
    ).to_excel(writer, sheet_name="Department")
pd.crosstab(
    df["Department"], df["Attrition"]
    ).to_excel(writer, sheet_name="Department_Attrition")
pd.crosstab(
    df["OverTime"], df["Attrition"]
    ).to_excel(writer, sheet_name="Overtime")
df.groupby("Department")["MonthlyIncome"].mean().to_frame(
        "Average_Salary"
    ).to_excel(writer, sheet_name="Salary")
pd.crosstab(
df["JobRole"], df["Attrition"]
    ).to_excel(writer, sheet_name="JobRole_Attrition")
pd.crosstab(
        df["Gender"], df["Attrition"]
    ).to_excel(writer, sheet_name="Gender_Attrition")
df.groupby("Attrition")["TotalWorkingYears"].mean().to_frame(
        "Average_Experience"
    ).to_excel(writer, sheet_name="Experience")
print("\n" + "=" * 60)
print("EXCEL ANALYSIS COMPLETED SUCCESSFULLY!")
print("Excel Report: HR_Analytics_Complete_Report.xlsx")
print("=" * 60)