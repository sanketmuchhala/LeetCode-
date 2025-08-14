SELECT e.name, b.bonus
FROM Employee e JOIN Bonus b
ON e.empid = b.empid
WHERE bonus < 1000 or bonus IS NULL;