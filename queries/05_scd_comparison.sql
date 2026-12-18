-- Compare membership home branch (not the physical visit branch).
WITH historical AS (
    SELECT p.home_branch_sk AS branch_sk,SUM(f.revenue) AS revenue
    FROM fact_visit f JOIN dim_person p ON p.person_sk=f.person_sk
    GROUP BY p.home_branch_sk
), current_state AS (
    SELECT p_current.home_branch_sk AS branch_sk,SUM(f.revenue) AS revenue
    FROM fact_visit f
    JOIN dim_person p ON p.person_sk=f.person_sk
    JOIN dim_person p_current ON p_current.person_id=p.person_id AND p_current.is_current
    GROUP BY p_current.home_branch_sk
)
SELECT b.branch_name,COALESCE(h.revenue,0) AS scd2_historical,
       COALESCE(c.revenue,0) AS scd1_current,
       COALESCE(c.revenue,0)-COALESCE(h.revenue,0) AS difference
FROM dim_branch b LEFT JOIN historical h ON h.branch_sk=b.branch_sk
LEFT JOIN current_state c ON c.branch_sk=b.branch_sk
ORDER BY b.branch_name
