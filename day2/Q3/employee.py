
import pandas as pd
from pandasql import sqldf

# Load CSV file
emps = pd.read_csv("emp_hdr.csv")

# A. Salary between 1500 and 2000
q1 = """
SELECT *
FROM emps
WHERE sal BETWEEN 1500 AND 2000
ORDER BY sal DESC
"""

print("\nA. Employees with salary between 1500 and 2000")
print(sqldf(q1, {"emps": emps}))


# B. Sorting employees
q2 = """
SELECT *
FROM emps
ORDER BY deptno ASC, job ASC, sal DESC
"""

print("\nB. Employees in sorted order")
print(sqldf(q2, {"emps": emps}))


# C. Jobwise employee summary
q3 = """
SELECT
job,
COUNT(*) AS total_employees,
SUM(sal) AS total_salary,
AVG(sal) AS average_salary,
MAX(sal) AS maximum_salary,
MIN(sal) AS minimum_salary
FROM emps
GROUP BY job
"""

print("\nC. Jobwise Employee Summary")
print(sqldf(q3, {"emps": emps}))
