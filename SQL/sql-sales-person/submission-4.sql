-- -- Write your query below
select distinct s.name
from sales_person s
left join orders o on o.sales_id = s.sales_id
where s.sales_id not in (
    select sales_id 
    from orders o
    join company c on o.com_id = c.com_id
    where c.name = 'CRIMSON'
)