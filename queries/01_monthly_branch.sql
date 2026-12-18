WITH monthly AS (
    SELECT f.event_branch_sk, d.month_start, COUNT(*) AS visit_count,
           SUM(f.revenue) AS revenue
    FROM fact_visit f JOIN dim_date d ON d.day=f.event_day
    GROUP BY f.event_branch_sk,d.month_start
)
SELECT b.branch_name,m.month_start,m.visit_count,m.revenue
FROM monthly m JOIN dim_branch b ON b.branch_sk=m.event_branch_sk
ORDER BY m.month_start,b.branch_name
