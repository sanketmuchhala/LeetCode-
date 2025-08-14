# Please write a DELETE statement and DO NOT write a SELECT statement.
# Write your MySQL query statement below
# Write your MySQL query statement below
DELETE
    email
FROM
    (SELECT
        class, COUNT(DISTINCT email) AS cnt
    FROM
        person
    GROUP BY email) AS temp_table
WHERE 
    cnt>=1