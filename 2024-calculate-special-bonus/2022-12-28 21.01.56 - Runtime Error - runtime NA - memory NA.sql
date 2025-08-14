# Write your MySQL query statement below
select employee_id,
    if(employee_id%2 != 0 and substring(name,1,1)!='M',salary) as bonus
from employees
