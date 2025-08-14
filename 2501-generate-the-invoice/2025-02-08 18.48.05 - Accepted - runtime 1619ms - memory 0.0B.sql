# Write your MySQL query statement below
with cte as (select invoice_id, sum(quantity*price),row_number() over(order by sum(quantity*price) desc,invoice_id) rnk from products join purchases using(product_id) group by 1)

select p.product_id, quantity, quantity*price price from products p join purchases using(product_id)
where invoice_id in (select invoice_id from cte where rnk=1)