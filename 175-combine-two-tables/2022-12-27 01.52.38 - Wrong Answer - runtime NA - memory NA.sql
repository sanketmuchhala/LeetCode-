# Write your MySQL query statement below
select person.firstName, person.lastName as 'People'
from 
    person
where person.personId in
(
    select personId from address 
);