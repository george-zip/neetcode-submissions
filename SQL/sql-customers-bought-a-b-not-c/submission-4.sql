-- Write your query below
with ab_buyers as (
    select o.customer_id 
    from orders o
    join orders o2 on o.customer_id = o2.customer_id
    where o.product_name = 'A'
    and o2.product_name = 'B'
), c_buyers as (
    select customer_id 
    from orders 
    where product_name = 'C'
)
select c.customer_id,
  c.customer_name
from customers c 
where c.customer_id in (
    select customer_id from ab_buyers
)
and c.customer_id not in (
    select customer_id from c_buyers
)
order by c.customer_name