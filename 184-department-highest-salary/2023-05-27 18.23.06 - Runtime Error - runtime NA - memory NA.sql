# Write your MySQL query statement below

select e.name as Employee, e.salary as Salary, d.name as Department from Employee e 
inner join Department d
on d.id = e.departmentId
inner join emp
on emp.maxSalary = e.salary and emp.departmentId = d.id



