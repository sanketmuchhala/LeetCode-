# Write your MySQL query statement below
SELECT EmployeeUNI.unique_id, name
FROM EmployeeUNI
RIGHT JOIN Employees USING (id);