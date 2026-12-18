WITH most_changed AS (
 SELECT person_id,COUNT(*)-1 AS change_count
 FROM dim_person GROUP BY person_id
 ORDER BY change_count DESC,person_id LIMIT 1
)
SELECT p.person_sk,p.person_id,p.name,b.branch_name,p.plan,p.valid_from,p.valid_to,p.is_current,m.change_count
FROM dim_person p JOIN most_changed m ON m.person_id=p.person_id
JOIN dim_branch b ON b.branch_sk=p.home_branch_sk
ORDER BY p.valid_from
