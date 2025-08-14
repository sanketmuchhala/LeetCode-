# Write your MySQL query statement below
select person.firstName, person.lastName as 'People'
from 
    person
where person.id in 
(
    select personId from address where city is null or state is null 
);