# Write your MySQL query statement 
WITH CTE AS(
SELECT id, 
       recordDate, 
       temperature,
       lag(temperature) over(order by recordDate) as pre_temp,
       lag(recordDate) over(order by recordDate) as pre_date
FROM Weather
)
SELECT id as Id 
FROM CTE 
WHERE temperature>pre_temp AND datediff(recordDate,pre_date)=1
