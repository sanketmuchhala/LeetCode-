# Write your MySQL query statement below
select person.firstName, person.lastName as 'People'
from 
    person
where person.personId not in 
(
    select personId from address 
);