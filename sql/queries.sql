-- SYNTHETIC HR attrition EDA (table: employees)

-- Overall attrition rate
SELECT AVG(attrition) AS attrition_rate, COUNT(*) AS employees, SUM(attrition) AS leavers
FROM employees;

-- Attrition by department
SELECT department, AVG(attrition) AS attrition_rate, COUNT(*) AS employees
FROM employees GROUP BY department ORDER BY attrition_rate DESC;

-- Attrition by overtime
SELECT overtime, AVG(attrition) AS attrition_rate, COUNT(*) AS employees
FROM employees GROUP BY overtime;

-- Attrition by job satisfaction score
SELECT job_satisfaction, AVG(attrition) AS attrition_rate, COUNT(*) AS employees
FROM employees GROUP BY job_satisfaction ORDER BY job_satisfaction;

-- Attrition by tenure band
SELECT CASE WHEN tenure_years < 2 THEN '0-2'
            WHEN tenure_years < 5 THEN '2-5'
            WHEN tenure_years < 10 THEN '5-10'
            ELSE '10+' END AS tenure_band,
       AVG(attrition) AS attrition_rate, COUNT(*) AS employees
FROM employees GROUP BY 1 ORDER BY attrition_rate DESC;

-- Average tenure, leavers vs stayers
SELECT attrition, AVG(tenure_years) AS avg_tenure_years, AVG(job_satisfaction) AS avg_satisfaction
FROM employees GROUP BY attrition;
