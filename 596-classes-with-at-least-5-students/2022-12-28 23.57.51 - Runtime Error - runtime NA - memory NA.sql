# Write your MySQL query statement below
select 
    class
from 
    (select
        class, COUNT(DISTINCT student) as num
    from
        courses
    group by class) as temp_table 
where 
    count(class)>=5
