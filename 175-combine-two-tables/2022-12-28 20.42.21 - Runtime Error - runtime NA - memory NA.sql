# Write your MySQL query statement below
select person.firstName, person.lastName as 'People'
from 
    person
where
(
    select personId from address 
);