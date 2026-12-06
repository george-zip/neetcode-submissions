-- Write your query below
select seller_name
from seller s
where s.seller_id not in (
    select seller_id from orders where sale_date between '2020-1-1' and '2020-12-31'
)
order by seller_name