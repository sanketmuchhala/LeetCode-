# Write your MySQL query statement below
select person.firstName, person.lastName
from 
    person
where
(
    select personId from address 
);