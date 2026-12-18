import os
import warnings
warnings.filterwarnings("ignore")
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
FILE_PATH = r"C:\Users\hp\Desktop\HR_Attrition Project1\HR_Attrition_Project.csv"
OUTPUT_FOLDER = "HR_Analytics_Output"
CHART_FOLDER = os.path.join(OUTPUT_FOLDER, "Charts")
os.makedirs(CHART_FOLDER, exist_ok=True)
sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 6)
df = pd.read_csv(FILE_PATH)
df.columns = df.columns.str.strip()
df = df.drop_duplicates()
df["Attrition"] = df["Attrition"].astype(str).str.strip().str.title()
df = df[df["Attrition"].isin(["Yes", "No"])].copy()
total_employees = df["EmployeeID"].nunique()
attrition_count = df[df["Attrition"] == "Yes"]["EmployeeID"].nunique()
active_count = df[df["Attrition"] == "No"]["EmployeeID"].nunique()
attrition_rate = (
    attrition_count / total_employees * 100
    if total_employees else 0
)
average_age = df["Age"].mean()
average_salary = df["MonthlyIncome"].mean()
average_experience = df["TotalWorkingYears"].mean()
overall_summary = pd.DataFrame({
    "Metric": [
        "Total Employees",
        "Attrition Employees",
        "Active Employees",
        "Attrition Rate",
        "Average Age",
        "Average Monthly Salary",
        "Average Experience"
    ],
    "Value": [
        total_employees,
        attrition_count,
        active_count,
        round(attrition_rate, 2),
        round(average_age, 2),
        round(average_salary, 2),
        round(average_experience, 2)
    ]
})
missing_values = pd.DataFrame({
    "Column": df.columns,
    "Missing_Count": df.isnull().sum().values,
    "Missing_Percentage": df.isnull().sum().values / len(df) * 100
})
department_analysis = df.groupby("Department").agg(
    Total_Employees=("EmployeeID", "nunique"),
    Attrition_Count=("Attrition", lambda x: (x == "Yes").sum()),
    Average_Salary=("MonthlyIncome", "mean")
).reset_index()
department_analysis["Attrition_Rate"] = (
    department_analysis["Attrition_Count"] /
    department_analysis["Total_Employees"] * 100
)
gender_analysis = df.groupby("Gender").agg(
    Total_Employees=("EmployeeID", "nunique"),
    Attrition_Count=("Attrition", lambda x: (x == "Yes").sum())
).reset_index()
df["AgeGroup"] = pd.cut(
    df["Age"],
    bins=[0, 30, 40, 50, 60, 100],
    labels=["Below 30", "31-40", "41-50", "51-60", "Above 60"]
)
age_analysis = df.groupby("AgeGroup", observed=False).agg(
    Total_Employees=("EmployeeID", "nunique"),
    Attrition_Count=("Attrition", lambda x: (x == "Yes").sum())
).reset_index()
jobrole_analysis = df.groupby("JobRole").agg(
    Total_Employees=("EmployeeID", "nunique"),
    Attrition_Count=("Attrition", lambda x: (x == "Yes").sum())
).reset_index()
overtime_analysis = df.groupby("OverTime").agg(
    Total_Employees=("EmployeeID", "nunique"),
    Attrition_Count=("Attrition", lambda x: (x == "Yes").sum())
).reset_index()
marital_analysis = df.groupby("MaritalStatus").agg(
    Total_Employees=("EmployeeID", "nunique"),
    Attrition_Count=("Attrition", lambda x: (x == "Yes").sum())
).reset_index()
salary_analysis = df.groupby("Department").agg(
    Average_Salary=("MonthlyIncome", "mean"),
    Maximum_Salary=("MonthlyIncome", "max"),
    Minimum_Salary=("MonthlyIncome", "min")
).reset_index()
experience_analysis = df.groupby("Attrition").agg(
    Average_Experience=("TotalWorkingYears", "mean"),
    Average_Company_Years=("YearsAtCompany", "mean"),
    Average_Role_Years=("YearsInCurrentRole", "mean")
).reset_index()
satisfaction_analysis = df.groupby("JobSatisfaction").agg(
    Total_Employees=("EmployeeID", "nunique"),
    Attrition_Count=("Attrition", lambda x: (x == "Yes").sum())
).reset_index()
travel_analysis = df.groupby("BusinessTravel").agg(
    Total_Employees=("EmployeeID", "nunique"),
    Attrition_Count=("Attrition", lambda x: (x == "Yes").sum())
).reset_index()
education_analysis = df.groupby("EducationField").agg(
    Total_Employees=("EmployeeID", "nunique"),
    Attrition_Count=("Attrition", lambda x: (x == "Yes").sum())
).reset_index()
performance_analysis = df.groupby("PerformanceRating").agg(
    Total_Employees=("EmployeeID", "nunique"),
    Attrition_Count=("Attrition", lambda x: (x == "Yes").sum())
).reset_index()
stock_analysis = df.groupby("StockOptionLevel").agg(
    Total_Employees=("EmployeeID", "nunique"),
    Attrition_Count=("Attrition", lambda x: (x == "Yes").sum())
).reset_index()
worklife_analysis = df.groupby("WorkLifeBalance").agg(
    Total_Employees=("EmployeeID", "nunique"),
    Attrition_Count=("Attrition", lambda x: (x == "Yes").sum())
).reset_index()
def save_chart(filename):
    plt.tight_layout()
    plt.savefig(
        os.path.join(CHART_FOLDER, filename),
        dpi=300,
        bbox_inches="tight"
    )
    plt.show()
    plt.close()
# CHART 1 - ATTRITION DONUT
plt.figure(figsize=(8, 6))
attrition_data = df["Attrition"].value_counts()
plt.pie(
    attrition_data,
    labels=attrition_data.index,
    autopct="%1.1f%%",
    startangle=90,
    colors=["#173B57", "#E74C3C"],
    wedgeprops={"width": 0.4, "edgecolor": "white"}
)
plt.title("Employee Attrition Distribution")
save_chart("01_Attrition_Donut.png")
# CHART 2 - DEPARTMENT BAR
plt.figure()
sns.barplot(
    data=department_analysis,
    x="Department",
    y="Attrition_Count",
    color="#2878B5"
)
plt.title("Attrition by Department")
plt.xticks(rotation=20)
save_chart("02_Department.png")
# CHART 3 - GENDER BAR
plt.figure()
sns.barplot(
    data=gender_analysis,
    x="Gender",
    y="Attrition_Count",
    hue="Gender",
    palette="Set2",
    legend=False
)
plt.title("Attrition by Gender")
save_chart("03_Gender.png")
# CHART 4 - AGE GROUP BAR
plt.figure()
sns.barplot(
    data=age_analysis,
    x="AgeGroup",
    y="Attrition_Count",
    color="#16A085"
)
plt.title("Attrition by Age Group")
save_chart("04_Age_Group.png")
# CHART 5 - JOB ROLE BAR
plt.figure(figsize=(11, 7))
sns.barplot(
    data=jobrole_analysis,
    x="Attrition_Count",
    y="JobRole",
    color="#7256A8"
)
plt.title("Attrition by Job Role")
save_chart("05_Job_Role.png")
# CHART 6 - OVERTIME DONUT
plt.figure(figsize=(8, 6))
overtime_data = df["OverTime"].value_counts()
plt.pie(
    overtime_data,
    labels=overtime_data.index,
    autopct="%1.1f%%",
    startangle=90,
    colors=["#16A085", "#E67E22"],
    wedgeprops={"width": 0.4, "edgecolor": "white"}
)
plt.title("Overtime Distribution")
save_chart("06_Overtime_Donut.png")
# CHART 7 - SALARY LINE
plt.figure(figsize=(10, 5))
salary_line = df.groupby("Department")["MonthlyIncome"].mean()
plt.plot(
    salary_line.index,
    salary_line.values,
    marker="o",
    markersize=9,
    linewidth=3,
    color="#2878B5"
)
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Monthly Salary")
plt.xticks(rotation=20)
plt.grid(True, alpha=0.3)
save_chart("07_Salary_Line.png")
# CHART 8 - EXPERIENCE BAR
plt.figure()
sns.barplot(
    data=experience_analysis,
    x="Attrition",
    y="Average_Experience",
    hue="Attrition",
    palette="Set1",
    legend=False
)
plt.title("Experience by Attrition")
save_chart("08_Experience.png")
# CHART 9 - SATISFACTION BAR
plt.figure()
sns.barplot(
    data=satisfaction_analysis,
    x="JobSatisfaction",
    y="Attrition_Count",
    color="#168C83"
)
plt.title("Attrition by Job Satisfaction")
save_chart("09_Satisfaction.png")
# CHART 10 - TRAVEL BAR
plt.figure()
sns.barplot(
    data=travel_analysis,
    x="BusinessTravel",
    y="Attrition_Count",
    color="#D18A32"
)
plt.title("Attrition by Business Travel")
plt.xticks(rotation=20)
save_chart("10_Travel.png")
# CHART 11 - EDUCATION AREA
plt.figure(figsize=(10, 5))
education_data = education_analysis.set_index(
    "EducationField"
)["Total_Employees"]
plt.fill_between(
    range(len(education_data)),
    education_data.values,
    alpha=0.4,
    color="#7256A8"
)
plt.plot(
    range(len(education_data)),
    education_data.values,
    marker="o",
    linewidth=3,
    color="#2878B5"
)
plt.xticks(
    range(len(education_data)),
    education_data.index,
    rotation=25
)
plt.title("Employee Distribution by Education")
save_chart("11_Education_Area.png")
# CHART 12 - MARITAL STATUS BAR
plt.figure()
sns.barplot(
    data=marital_analysis,
    x="MaritalStatus",
    y="Attrition_Count",
    color="#E67E22"
)
plt.title("Attrition by Marital Status")
save_chart("12_Marital.png")
# CHART 13 - CORRELATION HEATMAP
numeric_data = df.select_dtypes(include=np.number)
plt.figure(figsize=(14, 9))
sns.heatmap(
    numeric_data.corr(),
    cmap="coolwarm",
    annot=False
)
plt.title("HR Analytics Correlation Heatmap")
save_chart("13_Correlation_Heatmap.png")
# CHART 14 - AGE HISTOGRAM
plt.figure(figsize=(9, 5))
sns.histplot(
    data=df,
    x="Age",
    bins=20,
    kde=True,
    color="#2878B5"
)
plt.title("Employee Age Distribution")
save_chart("14_Age_Histogram.png")
# CHART 15 - EXPERIENCE BOXPLOT
plt.figure(figsize=(9, 5))
sns.boxplot(
    data=df,
    x="Attrition",
    y="TotalWorkingYears",
    hue="Attrition",
    palette="Set2",
    legend=False
)
plt.title("Experience vs Attrition")
save_chart("15_Experience_Boxplot.png")
report_path = os.path.join(
    OUTPUT_FOLDER,
    "HR_Analytics_Complete_Report.xlsx"
)
with pd.ExcelWriter(report_path, engine="openpyxl") as writer:
    overall_summary.to_excel(writer, sheet_name="Overall_Summary", index=False)
    df.to_excel(writer, sheet_name="Employee_Data", index=False)
    missing_values.to_excel(writer, sheet_name="Missing_Values", index=False)
    department_analysis.to_excel(writer, sheet_name="Department", index=False)
    gender_analysis.to_excel(writer, sheet_name="Gender", index=False)
    age_analysis.to_excel(writer, sheet_name="Age_Group", index=False)
    jobrole_analysis.to_excel(writer, sheet_name="Job_Role", index=False)
    overtime_analysis.to_excel(writer, sheet_name="Overtime", index=False)
    marital_analysis.to_excel(writer, sheet_name="Marital_Status", index=False)
    salary_analysis.to_excel(writer, sheet_name="Salary", index=False)
    experience_analysis.to_excel(writer, sheet_name="Experience", index=False)
    satisfaction_analysis.to_excel(writer, sheet_name="Satisfaction", index=False)
    travel_analysis.to_excel(writer, sheet_name="Business_Travel", index=False)
    education_analysis.to_excel(writer, sheet_name="Education", index=False)
    performance_analysis.to_excel(writer, sheet_name="Performance", index=False)
    stock_analysis.to_excel(writer, sheet_name="Stock_Option", index=False)
    worklife_analysis.to_excel(writer, sheet_name="Work_Life_Balance", index=False)
print("\nHR ANALYTICS PROJECT COMPLETED")
print("Total Employees:", total_employees)
print("Attrition Employees:", attrition_count)
print("Active Employees:", active_count)
print("Attrition Rate:", round(attrition_rate, 2), "%")
print("Average Age:", round(average_age, 2))
print("Average Salary:", round(average_salary, 2))
print("Average Experience:", round(average_experience, 2))
print("15 Charts Created Successfully")
print("Excel Report:", report_path)
print("Charts Folder:", CHART_FOLDER)