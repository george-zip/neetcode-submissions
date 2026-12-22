-- Write your query below
select name,
sum(
    case 
        when r.user_id is null then 0
        else distance
    end
) as travelled_distance
from users u
left join rides r on r.user_id = u.id
group by 1
order by travelled_distance desc, name asc