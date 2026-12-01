-- Write your query below
select e.student_id, 
  e.exam_id,
  e.score
from exam_results e
where (e.student_id, e.exam_id) = (
    select e2.student_id, e2.exam_id
    from exam_results e2
    where e2.student_id = e.student_id
    order by e2.score desc, exam_id asc
    limit 1
)
order by student_id