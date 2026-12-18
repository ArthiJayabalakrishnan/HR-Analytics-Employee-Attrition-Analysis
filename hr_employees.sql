CREATE DATABASE hr_analytics;
USE hr_analytics;
-- 1. Total Employees
SELECT COUNT(*) AS Total_Employees
FROM hr_data;
-- 2. Active Employees
SELECT COUNT(*) AS Active_Employees
FROM hr_data
WHERE Attrition = 'No';
-- 3. Attrition Employees
SELECT COUNT(*) AS Attrition_Employees
FROM hr_data
WHERE Attrition = 'Yes';
-- 4. Attrition Rate
SELECT ROUND(
    SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END)
    * 100.0 / COUNT(*), 2
) AS Attrition_Rate
FROM hr_data;
-- 5. Average Age
SELECT ROUND(AVG(Age),2) AS Average_Age
FROM hr_data;
-- 6. Average Salary
SELECT ROUND(AVG(MonthlyIncome),2) AS Average_Salary
FROM hr_data;
-- 7. Department Analysis
SELECT Department, COUNT(*) AS Employees
FROM hr_data
GROUP BY Department;
-- 8. Department Attrition
SELECT Department,
SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) AS Attrition_Count
FROM hr_data
GROUP BY Department;
-- 9. Gender Analysis
SELECT Gender, COUNT(*) AS Employees
FROM hr_data
GROUP BY Gender;
-- 10. Gender Attrition
SELECT Gender, COUNT(*) AS Attrition_Count
FROM hr_data
WHERE Attrition='Yes'
GROUP BY Gender;
-- 11. Job Role Analysis
SELECT JobRole, COUNT(*) AS Employees
FROM hr_data
GROUP BY JobRole;
-- 12. Overtime Analysis
SELECT OverTime, COUNT(*) AS Employees
FROM hr_data
GROUP BY OverTime;
-- 13. Overtime Attrition
SELECT OverTime, COUNT(*) AS Attrition_Count
FROM hr_data
WHERE Attrition='Yes'
GROUP BY OverTime;
-- 14. Marital Status
SELECT MaritalStatus, COUNT(*) AS Employees
FROM hr_data
GROUP BY MaritalStatus;
-- 15. Age Group Analysis
SELECT
CASE
WHEN Age <= 30 THEN 'Below 30'
WHEN Age <= 40 THEN '31-40'
WHEN Age <= 50 THEN '41-50'
ELSE 'Above 50'
END AS Age_Group,
COUNT(*) AS Employees
FROM hr_data
GROUP BY Age_Group;
-- 16. Experience Analysis
SELECT Attrition, AVG(TotalWorkingYears) AS Average_Experience
FROM hr_data
GROUP BY Attrition;
-- 17. Salary by Department
SELECT Department, ROUND(AVG(MonthlyIncome),2) AS Average_Salary
FROM hr_data
GROUP BY Department;
-- 18. Job Satisfaction
SELECT JobSatisfaction, COUNT(*) AS Employees
FROM hr_data
GROUP BY JobSatisfaction;
-- 19. Business Travel
SELECT BusinessTravel, COUNT(*) AS Employees
FROM hr_data
GROUP BY BusinessTravel;
-- 20. Education Analysis
SELECT EducationField, COUNT(*) AS Employees
FROM hr_data
GROUP BY EducationField;
-- 21. Performance Rating
SELECT PerformanceRating, COUNT(*) AS Employees
FROM hr_data
GROUP BY PerformanceRating;
-- 22. Work Life Balance
SELECT WorkLifeBalance, COUNT(*) AS Employees
FROM hr_data
GROUP BY WorkLifeBalance;
-- 23. Stock Option Analysis
SELECT StockOptionLevel, COUNT(*) AS Employees
FROM hr_data
GROUP BY StockOptionLevel;
-- 24. Distance from Home
SELECT Attrition, ROUND(AVG(DistanceFromHomeKM),2) AS Average_Distance
FROM hr_data
GROUP BY Attrition;
-- 25. Top 10 Highest Salary
SELECT EmployeeID, Department, JobRole, MonthlyIncome
FROM hr_data
ORDER BY MonthlyIncome DESC
LIMIT 10;
-- 26. Employees with Long Experience
SELECT EmployeeID, TotalWorkingYears, Attrition
FROM hr_data
WHERE TotalWorkingYears >= 20;
-- 27. Attrition by Department and Gender
SELECT Department, Gender, COUNT(*) AS Attrition_Count
FROM hr_data
WHERE Attrition='Yes'
GROUP BY Department, Gender;
-- 28. Average Years at Company
SELECT Attrition, AVG(YearsAtCompany) AS Average_Years
FROM hr_data
GROUP BY Attrition;
-- 29. Training Analysis
SELECT TrainingTimesLastYear, COUNT(*) AS Employees
FROM hr_data
GROUP BY TrainingTimesLastYear
ORDER BY TrainingTimesLastYear;
-- 30. Duplicate Employee Records
SELECT EmployeeID, COUNT(*) AS Duplicate_Count
FROM hr_data
GROUP BY EmployeeID
HAVING COUNT(*) > 1;