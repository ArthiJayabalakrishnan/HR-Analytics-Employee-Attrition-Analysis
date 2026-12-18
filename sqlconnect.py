import mysql.connector
try:
    # 1. MySQL Connection
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="hr_analytics"
    )
    cursor = conn.cursor()
    print("MySQL Connected Successfully!")
    # 2.SQL Queries
    queries = [
        # 1
        ("Total Employees",
         "SELECT COUNT(*) FROM hr_employee"),
        # 2
        ("Attrition Count",
         "SELECT Attrition, COUNT(*) FROM hr_employee GROUP BY Attrition"),
        # 3
        ("Attrition Percentage",
         """SELECT Attrition,
         ROUND(COUNT(*)*100.0/(SELECT COUNT(*) FROM hr_employee),2)
         FROM hr_employee GROUP BY Attrition"""),
        # 4
        ("Department Wise Employees",
         "SELECT Department, COUNT(*) FROM hr_employee GROUP BY Department"),
        # 5
        ("Department Wise Attrition",
         """SELECT Department, Attrition, COUNT(*)
         FROM hr_employee GROUP BY Department, Attrition"""),
        # 6
        ("Gender Wise Employees",
         "SELECT Gender, COUNT(*) FROM hr_employee GROUP BY Gender"),
        # 7
        ("Gender Wise Attrition",
         """SELECT Gender, Attrition, COUNT(*)
         FROM hr_employee GROUP BY Gender, Attrition"""),
        # 8
        ("Average Monthly Salary",
         "SELECT ROUND(AVG(MonthlyIncome),2) FROM hr_employee"),
        # 9
        ("Department Wise Average Salary",
         """SELECT Department, ROUND(AVG(MonthlyIncome),2)
         FROM hr_employee GROUP BY Department"""),
        # 10
        ("Highest Salary",
         "SELECT MAX(MonthlyIncome) FROM hr_employee"),
        # 11
        ("Lowest Salary",
         "SELECT MIN(MonthlyIncome) FROM hr_employee"),
        # 12
        ("Overtime vs Attrition",
         """SELECT OverTime, Attrition, COUNT(*)
         FROM hr_employee GROUP BY OverTime, Attrition"""),
        # 13
        ("Average Age by Department",
         """SELECT Department, ROUND(AVG(Age),2)
         FROM hr_employee GROUP BY Department"""),
        # 14
        ("Age Group Analysis",
         """SELECT
         CASE
         WHEN Age < 25 THEN 'Below 25'
         WHEN Age BETWEEN 25 AND 35 THEN '25-35'
         WHEN Age BETWEEN 36 AND 45 THEN '36-45'
         WHEN Age BETWEEN 46 AND 55 THEN '46-55'
         ELSE 'Above 55'
         END, COUNT(*)
         FROM hr_employee
         GROUP BY 1
         ORDER BY MIN(Age)"""),
        # 15
        ("Job Role Wise Employees",
         """SELECT JobRole, COUNT(*)
         FROM hr_employee GROUP BY JobRole
         ORDER BY COUNT(*) DESC"""),
        # 16
        ("Job Role Wise Attrition",
         """SELECT JobRole, Attrition, COUNT(*)
         FROM hr_employee GROUP BY JobRole, Attrition"""),
        # 17
        ("Job Satisfaction Analysis",
         """SELECT JobSatisfaction, COUNT(*)
         FROM hr_employee GROUP BY JobSatisfaction"""),
        # 18
        ("Environment Satisfaction Analysis",
         """SELECT EnvironmentSatisfaction, COUNT(*)
         FROM hr_employee GROUP BY EnvironmentSatisfaction"""),
        # 19
        ("Work Life Balance Analysis",
         """SELECT WorkLifeBalance, COUNT(*)
         FROM hr_employee GROUP BY WorkLifeBalance"""),
        # 20
        ("Performance Rating Analysis",
         """SELECT PerformanceRating, COUNT(*)
         FROM hr_employee GROUP BY PerformanceRating"""),
        # 21
        ("Average Working Experience",
         "SELECT ROUND(AVG(TotalWorkingYears),2) FROM hr_employee"),
        # 22
        ("Average Years at Company",
         "SELECT ROUND(AVG(YearsAtCompany),2) FROM hr_employee"),
        # 23
        ("Experience vs Attrition",
         """SELECT Attrition, ROUND(AVG(TotalWorkingYears),2)
         FROM hr_employee GROUP BY Attrition"""),
        # 24
        ("Business Travel vs Attrition",
         """SELECT BusinessTravel, Attrition, COUNT(*)
         FROM hr_employee GROUP BY BusinessTravel, Attrition"""),
        # 25
        ("Education Field Wise Employees",
         """SELECT EducationField, COUNT(*)
         FROM hr_employee GROUP BY EducationField"""),
        # 26
        ("Training Times Analysis",
         """SELECT TrainingTimesLastYear, COUNT(*)
         FROM hr_employee GROUP BY TrainingTimesLastYear"""),
        # 27
        ("Salary Hike vs Attrition",
         """SELECT Attrition, ROUND(AVG(PercentSalaryHike),2)
         FROM hr_employee GROUP BY Attrition"""),
        # 28
        ("Job Level Wise Attrition",
         """SELECT JobLevel, Attrition, COUNT(*)
         FROM hr_employee GROUP BY JobLevel, Attrition"""),
        # 29
        ("Distance From Home vs Attrition",
         """SELECT Attrition, ROUND(AVG(DistanceFromHomeKM),2)
         FROM hr_employee GROUP BY Attrition"""),
        # 30
        ("Stock Option Level vs Attrition",
         """SELECT StockOptionLevel, Attrition, COUNT(*)
         FROM hr_employee GROUP BY StockOptionLevel, Attrition""")
    ]
    # 3. Execute Queries
    for number, (title, query) in enumerate(queries, start=1):
        print("\n" + "=" * 60)
        print("QUERY", number, ":", title)
        print("=" * 60)
        cursor.execute(query)
        results = cursor.fetchall()
        for row in results:
            print(row)
    print("\n30 SQL QUERIES EXECUTED SUCCESSFULLY!")
    cursor.close()
    conn.close()
except mysql.connector.Error as error:
    print("MySQL Error:", error)