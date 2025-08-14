# Write your MySQL query statement below
select emp.salary as SecondHighestSalary
from (select 2 as id from dual) d 
left join (select salary, row_number() over (order by salary desc) seqnum from employee group by salary) emp 
on d.id = emp.seqnum